# My weekly research digest

Every Monday this finds new papers in your journals and PubMed, has an AI rank them
against your research interests, and publishes the results to your own website.

Setup takes about 15 minutes in your web browser.

---

## Before you start

You need two free accounts:

**1. GitHub.** Go to <https://github.com/signup> and create an account. Confirm your email.

**2. An OpenRouter key.** This lets your digest use a free AI model.

1. Go to <https://openrouter.ai> and click **Sign in**. Signing in with Google or GitHub is fastest.
2. Click your profile picture (top right), then **Keys**.
3. Click **Create Key**. Name it `tocify`. Leave the credit limit blank. Click **Create**.
4. **Copy the key and paste it somewhere safe** (it starts with `sk-or-v1-`). OpenRouter *only shows it once*. Paste
   it somewhere safe, like a note, for the next step.

---

## Set up your digest

Do these in order:

### Step 1. Make your own copy of the repository

1. Open <https://github.com/SamSievertsen/tocify-template>.
2. Click the green **Use this template** button, then **Create a new repository**.
3. Repository name: `tocify`. Leave it **Public**.
4. Click **Create repository**.

You are now in your own copy. Everything below happens here

### Step 2. Add your OpenRouter key

1. Click **Settings** (the gear icon at the top of your repository in the far right).
2. In the left sidebar, click **Secrets and variables**, then **Actions**.
3. Click the green **New repository secret**.
4. Name it: `OPENROUTER_API_KEY` (exactly this, capitals and underscores - you can just copy paste the name).
5. Secret: paste your OpenRouter key that you stored earlier.
6. Click **Add secret**.

Your key now stays private! 

### Step 3. Let your digest save its work

1. Still in **Settings**, in the left sidebar, click **Actions**, then **General**.
2. Scroll down to **Workflow permissions**.
3. Choose **Read and write permissions**.
4. Tick **Allow GitHub Actions to create and approve pull requests**.
5. Click **Save**.

### Step 4. Turn on your website

1. Still in **Settings**, in the left sidebar, click **Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.

There is no save button. It applies straight away :)

### Step 5. Describe your research

1. Click the **Code** tab (top left), then click **my-digest.md**.
2. Click the **pencil icon** (top right of the file) to edit it.
3. Replace the line that starts *Replace this paragraph* with 3 to 5 sentences about your research.
4. Replace the line that starts *Replace with a journal* with your must-read journals, one per line, each starting with `- `.
5. Click the green **Commit changes...** button, then **Commit changes** again.

### Step 6. Let the AI draft your settings

1. Click the **Actions** tab.
   - If you see a message about enabling workflows, click the green button to enable them.
2. In the left sidebar, click **Draft my settings**.
3. On the right, click **Run workflow**, then the green **Run workflow** in the dropdown.
4. Wait about two minutes, then refresh the page and click the run at the top of the list.
5. The summary has a link to **your pull request**. Click it.

### Step 7. Review and accept the draft

1. On the pull request, click **Files changed** to read what was drafted: a title, 3 or 4
   sections, keywords, and PubMed searches. Every journal and search has already been
   checked against PubMed.
2. Happy with it? Click **Conversation**, then **Merge pull request**, then **Confirm merge**.

You can change anything later by editing `my-digest.md`, or run Draft my settings again.

### Step 8. Check everything

1. **Actions** tab → **Setup check** (left sidebar) → **Run workflow** → **Run workflow**.
2. After a minute, open the run. You want all green checks.
3. Anything red says exactly where to click to fix it. Fix it, then run Setup check again.

### Step 9. Build your first digest

1. **Actions** tab → **Weekly digest** → **Run workflow** → **Run workflow**.
2. It takes 5 to 40 minutes, depending on a host of factors (notably, the GitHub server queue).
3. Your website: `https://YOUR-GITHUB-USERNAME.github.io/tocify/`
   (Setup check also shows the exact link.)

**Done.** It now runs by itself every Monday morning!

---

## Day to day

**Changing what you get.** Edit `my-digest.md` (pencil icon, then Commit changes). To see the
effect right away, run **Weekly digest** in actions manually. Otherwise whatever you change will
apply the next Monday.

**Too many papers in a section?** Raise its `Minimum score`, say from 0.6 to 0.7 to be more 
selective.

**Too few?** Lower it, or add keywords to that section.

**If something breaks** you will get an issue in this repository titled *This week's digest
did not finish*. Usually you do nothing: most failures are temporary and the next run
fixes itself, and the issue closes on its own. If it happens two weeks in a row, run
**Setup check**.

**Updates.** The code lives in a shared engine, so fixes and improvements should reach you
automatically. You never need to update anything here (unless you want to).

---

## How it works

Your repository holds only your settings (`my-digest.md`), your latest digest (`digest.md`),
and three short workflow files that call the shared engine at
<https://github.com/SamSievertsen/tocify-engine>. Each Monday the engine reads your
journals, PubMed searches, and feeds; keeps the most promising few hundred papers; has a free
AI model score each one against your research description; and publishes the best to your site.

Scores come from the title and abstract only. The AI has not read the paper. Treat a high
score as *worth opening* and nothing more.

---

Built on [tocify](https://github.com/voytek/tocify) by Bradley Voytek, inspired by work by
[Renee (Hui Xin) Ng](https://github.com/nghuixin). Maintained by Sam Sievertsen.
