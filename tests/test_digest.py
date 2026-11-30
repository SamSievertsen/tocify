"""
Offline tests for the parts of digest.py that have broken in production.

Run:  python -m unittest discover -s tests -v
No network, no API key. Each test names the failure it guards against.
"""
import json
import os
import sys
import types
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import digest as d  # noqa: E402


ITEM = {"id": "abc", "section": d.SECTION_IDS[0], "score": 0.8, "why": "w", "tags": ["t"]}


def as_json(x):
    return json.dumps(x)


class FakeClient:
    """Stands in for the OpenAI SDK client. `replies` is a list of strings or
    exceptions, consumed one per chat.completions.create() call."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []

    @property
    def chat(self):
        return types.SimpleNamespace(completions=types.SimpleNamespace(create=self._create))

    def _create(self, **kw):
        self.calls.append((kw["model"], "response_format" in kw))
        r = self.replies.pop(0) if self.replies else as_json({"ranked": [ITEM]})
        if isinstance(r, Exception):
            raise r
        msg = types.SimpleNamespace(content=r)
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=msg)],
                                     error=None, model_extra={})


def reset_model_state(candidates):
    d._working.update(model=None, schema=None)
    d._candidates = list(candidates)


class NormalizeResult(unittest.TestCase):
    """2026-11-23: model returned a bare JSON array in plain-JSON mode and the run
    died with AttributeError: 'list' object has no attribute 'get'."""

    def shape(self, raw):
        return d.normalize_result(d.extract_json(raw))

    def test_bare_array(self):
        self.assertEqual(self.shape(as_json([ITEM]))["ranked"], [ITEM])

    def test_correct_object(self):
        self.assertEqual(self.shape(as_json({"ranked": [ITEM]}))["ranked"], [ITEM])

    def test_alternative_key(self):
        self.assertEqual(self.shape(as_json({"results": [ITEM]}))["ranked"], [ITEM])

    def test_single_unwrapped_object(self):
        self.assertEqual(self.shape(as_json(ITEM))["ranked"], [ITEM])

    def test_array_inside_prose(self):
        raw = "Here are the results:\n" + as_json([ITEM]) + "\nHope that helps."
        self.assertEqual(self.shape(raw)["ranked"], [ITEM])

    def test_fenced_array(self):
        raw = "```json\n" + as_json([ITEM]) + "\n```"
        self.assertEqual(self.shape(raw)["ranked"], [ITEM])

    def test_non_dict_entries_dropped(self):
        self.assertEqual(self.shape(as_json([ITEM, "junk", 3]))["ranked"], [ITEM])

    def test_list_of_only_junk_is_rejected(self):
        with self.assertRaises(ValueError):
            self.shape(as_json(["a", "b"]))

    def test_unrecognisable_shape_is_rejected(self):
        with self.assertRaises(ValueError):
            d.normalize_result("just a string")

    def test_no_json_at_all_is_rejected(self):
        with self.assertRaises(ValueError):
            d.extract_json("I cannot help with that.")


class TriageSurvivesBadOutput(unittest.TestCase):

    def items(self, n):
        return [{"id": f"i{k}", "source": "S", "title": f"t{k}", "summary": ""} for k in range(n)]

    def run_triage(self, client, n_items):
        interests = {"keywords": [], "narrative": ""}
        return d.triage(client, interests, self.items(n_items), "{{KEYWORDS}}{{NARRATIVE}}{{ITEMS}}")

    def test_exact_regression_bare_array_on_batch_two(self):
        reset_model_state(["m1"])
        good = as_json({"ranked": [ITEM]})
        client = FakeClient([good, as_json([ITEM]), good])
        res = self.run_triage(client, 3 * d.BATCH_SIZE)
        self.assertEqual(res["warnings"], [])

    def test_batch_that_raises_anything_is_skipped_not_fatal(self):
        reset_model_state(["m1"])
        good = as_json({"ranked": [ITEM]})
        # Batch 2: every attempt, on every model and mode, raises something unexpected.
        client = FakeClient([good, KeyError("x"), KeyError("x"), good])
        res = self.run_triage(client, 3 * d.BATCH_SIZE)
        self.assertEqual(len(res["warnings"]), 1)
        self.assertIn("1 of 3", res["warnings"][0])

    def test_all_batches_failing_still_raises(self):
        reset_model_state(["m1"])
        client = FakeClient([ValueError("bad")] * 50)
        with self.assertRaises(RuntimeError):
            self.run_triage(client, 2 * d.BATCH_SIZE)


class ModelOrdering(unittest.TestCase):

    def test_schema_mode_tried_on_every_model_before_plain_json(self):
        reset_model_state(["dead1", "dead2", "good"])
        client = FakeClient([ValueError("404"), ValueError("404"), as_json({"ranked": [ITEM]})])
        d.triage_batch(client, "p")
        self.assertEqual(client.calls, [("dead1", True), ("dead2", True), ("good", True)])

    def test_working_model_is_reused(self):
        reset_model_state(["dead", "good"])
        client = FakeClient([ValueError("404"), as_json({"ranked": [ITEM]})])
        d.triage_batch(client, "p")
        client.calls.clear()
        d.triage_batch(client, "p")
        self.assertEqual(client.calls, [("good", True)])


class Discovery(unittest.TestCase):
    """2026-11: every pinned model had been retired, so every batch fell through to
    the auto-router. Discovery should find real free models instead."""

    @staticmethod
    def m(mid, free=True, schema=True, out=("text",), ctx=131072):
        return {"id": mid,
                "pricing": {"prompt": "0" if free else "0.000001", "completion": "0"},
                "supported_parameters": ["structured_outputs"] if schema else ["temperature"],
                "architecture": {"output_modalities": list(out)},
                "context_length": ctx}

    def test_filters_and_orders(self):
        catalog = [
            self.m("vendor/small-3b:free"),                       # too small
            self.m("vendor/paid-70b", free=False),                # not free
            self.m("vendor/noschema-70b:free", schema=False),     # no structured output
            self.m("google/lyria-3-pro-preview"),                 # music model
            self.m("vendor/image-gen-40b:free", out=("image",)),  # not text out
            self.m("vendor/shortctx-90b:free", ctx=8000),         # context too short
            self.m("vendor/llama-guard-8b:free"),                 # safety classifier
            self.m("openrouter/free"),                            # router, handled separately
            self.m("vendor/mid-31b:free"),
            self.m("vendor/big-120b-a12b:free"),
            self.m("vendor/unsized-flash:free"),
        ]
        self.assertEqual(d.rank_free_models(catalog),
                         ["vendor/big-120b-a12b:free", "vendor/mid-31b:free",
                          "vendor/unsized-flash:free"])

    def test_size_parsing(self):
        self.assertEqual(d.model_size_b("nvidia/nemotron-3-super-120b-a12b:free"), 120)
        self.assertEqual(d.model_size_b("google/gemma-4-31b-it:free"), 31)
        self.assertEqual(d.model_size_b("liquid/lfm-3-1.7b:free"), 1.7)
        self.assertIsNone(d.model_size_b("baidu/ernie-5.5-flash-preview:free"))

    def test_candidates_order_pinned_then_discovered_then_router(self):
        saved = (d.MODEL_CHAIN, d.discover_free_models)
        try:
            d.MODEL_CHAIN = ["pinned/a:free", "openrouter/free"]
            d.discover_free_models = lambda: ["pinned/a:free", "found/x:free", "found/y:free"]
            d._candidates = None
            self.assertEqual(d.candidate_models(),
                             ["pinned/a:free", "found/x:free", "found/y:free", "openrouter/free"])
        finally:
            d.MODEL_CHAIN, d.discover_free_models = saved
            d._candidates = None


class EarlierRegressions(unittest.TestCase):

    def test_empty_env_var_falls_back_to_default(self):
        os.environ["TOCIFY_TEST_EMPTY"] = ""
        try:
            self.assertEqual(d._env_str("TOCIFY_TEST_EMPTY", "dflt"), "dflt")
        finally:
            del os.environ["TOCIFY_TEST_EMPTY"]

    def test_dedupe_merges_subtitle_variant(self):
        a = {"id": "a", "source": "JAMA Network Open",
             "title": "Preventing Firearm-Related Suicide Deaths Among Youth",
             "link": "https://jama/x", "published_utc": None, "summary": "short"}
        b = {"id": "b", "source": "JAMA Netw Open (PubMed)",
             "title": "Preventing Firearm-Related Suicide Deaths Among Youth-Action Is the Antidote.",
             "link": "https://pubmed/1", "published_utc": None, "summary": "a much longer abstract"}
        out = d.dedupe([a, b])
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["link"], "https://jama/x")
        self.assertEqual(out[0]["summary"], "a much longer abstract")


if __name__ == "__main__":
    unittest.main()
