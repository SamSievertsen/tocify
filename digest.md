# Weekly ToC Digest, week of 2026-11-30

New papers on suicidality, intensive longitudinal data, and computational methods, scanned automatically each Monday and ranked against the [interests](interests.html) that drive this digest. Scores are a language model's judgement from the title and abstract only, so read them as triage and not as appraisal.

| Section | Kept | Threshold |
|---|---:|---:|
| Suicide & self-harm | 20 | ≥ 0.55 |
| Intensive longitudinal & sensing | 7 | ≥ 0.60 |
| ML & dynamical systems methods | 3 | ≥ 0.65 |
| Adjacent mental health, genetics & neurobiology | 1 | ≥ 0.62 |

*31 kept from 280 scored, out of 1047 gathered across 42 journal feeds and 11 PubMed queries in the last 7 days. Spanning 23 sources; 23 of 31 include an abstract.*

---

## Suicide & self-harm

### [Timing is everything: Modeling the temporal dynamics of suicidal ideation.](https://pubmed.ncbi.nlm.nih.gov/43103545/)

*J Affect Disord (PubMed)* · **0.90** · 2026-11-27

`suicidal ideation` `transformer` `time-series prediction` `machine learning` `outpatients`

Trains a transformer-based time-series model on dynamic item-level data from 2045 outpatients across the first 10 sessions to predict next-session suicidal ideation. Combines a suicide outcome, machine learning, and temporal dynamics at scale.

<details><summary>Abstract snippet</summary>

OBJECTIVE: Suicidal ideation (SI) is a critical clinical concern, yet most predictive approaches rely on static or aggregate measures that overlook its session-to-session dynamics. This study aimed to improve next-session SI prediction by integrating dynamic item-level data and identifying the clinical features that contribute most strongly throughout treatment. METHODS: Data from 2045 outpatients were analyzed across the first 10 sessions. A transformer-based time-series model was trained to…

</details>

### [Identifying youth at risk for suicidal ideation using machine learning: Integrating clinical utility and model interpretability.](https://pubmed.ncbi.nlm.nih.gov/43094886/)

*Digit Health (PubMed)* · **0.88** · 2026-11-17

`youth` `suicidal ideation` `machine learning` `calibration` `interpretability`

Classifies concurrent suicidal ideation in 4,196 Korean adolescents from a national panel using machine learning, evaluating discrimination, calibration, clinical utility, and interpretability together. Large youth sample with calibration and clinical-utility framing, though classification is concurrent rather than prospective.

<details><summary>Abstract snippet</summary>

OBJECTIVE: Using youth suicidal ideation classification as a clinically important case, this study aimed to classify concurrent suicidal ideation and examine the value of evaluating machine learning models across discrimination, calibration, clinical utility, and interpretability. METHODS: Data were drawn from Wave 7 (collected August-November 2024) of the Korean Children and Youth Panel Survey 2018, a nationally representative panel of Korean adolescents and emerging adults (N = 4,196). Five…

</details>

### [Prediction Models for Suicidal Behavior Among Adolescent Students Based on Longitudinal Study Data: A Systematic Review and Meta-Analysis.](https://pubmed.ncbi.nlm.nih.gov/43087402/)

*Behav Sci (Basel) (PubMed)* · **0.86** · 2026-11-04

`adolescent` `suicidal behavior` `machine learning` `prediction` `meta-analysis`

Systematic review and meta-analysis of longitudinal machine-learning models predicting future suicidal behavior in adolescent students, with PROBAST+AI risk-of-bias assessment and a bivariate random-effects synthesis. Directly targets adolescent suicide prediction with methodological rigor.

<details><summary>Abstract snippet</summary>

BACKGROUND: Suicidal behavior is common among adolescents, yet most affected individuals do not receive medical care. Predicting suicidal behavior in school settings may support early prevention. METHODS: We systematically reviewed longitudinal studies of machine-learning models predicting future suicidal behavior in adolescent students. Eight databases were searched through September 2026; risk of bias and applicability were assessed using PROBAST + AI. A bivariate random-effects model jointly…

</details>

### [Young people at risk of suicide. Ecological momentary assessment and digital safety planning in a case series.](https://pubmed.ncbi.nlm.nih.gov/43075081/)

*Front Psychiatry (PubMed)* · **0.86** · 2026-11-03

`youth` `EMA` `safety planning` `suicide` `case series`

Reports feasibility, acceptability, and clinical trajectories of ecological momentary assessment plus digital safety planning in young people after a suicidal crisis. Combines ILD and a safety-planning intervention in a youth suicide population, limited by a case-series design.

<details><summary>Abstract snippet</summary>

BACKGROUND: Young people remain at high risk of recurrent suicidal behavior following a suicidal crisis, highlighting the need for innovative strategies to support post-crisis care. Digital interventions, including Ecological Momentary Assessment (EMA) and digital Safety Planning, may facilitate continuous monitoring and personalized support during this vulnerable period, describing the feasibility, acceptability, and clinical trajectories associated with EMA and digital Safety Planning across…

</details>

### [Weekly intensive longitudinal assessment as a therapeutic adjunct for adolescent suicide risk: An observational study](https://www.sciencedirect.com/science/article/pii/S0165032726016150?dgcid=rss_sd_all)

*J Affective Disorders* · **0.86**

`intensive longitudinal` `adolescent` `suicide risk` `observational` `adjunct`

Weekly intensive longitudinal assessment used as a therapeutic adjunct for adolescent suicide risk in an observational study. Hits ILD design, a youth population, and a suicide outcome together.

### [Association Between Suicidal Ideation and Depressive Symptoms in Patients With Major Depressive, Bipolar, and Borderline Personality Disorder: An Ecological Momentary Assessment Study.](https://pubmed.ncbi.nlm.nih.gov/43055649/)

*J Clin Psychiatry (PubMed)* · **0.85** · 2026-11-18

`suicidal ideation` `EMA` `intensive longitudinal` `mood disorders` `short-timescale`

EMA study of 77 depressed patients testing whether suicidal ideation, which fluctuates on an hours timescale, tracks momentary depressive symptoms. Captures short-timescale risk dynamics with intensive longitudinal data, though in adults rather than youth.

<details><summary>Abstract snippet</summary>

Objective: Suicidal ideation (SI), ranging from passive death wishes to active suicide plans, frequently occurs among patients with mood disorders during a major depressive episode. However, SI fluctuates on time scale of hours; whether this variation is explained by momentary changes in concurrent depressive symptoms remains unknown. Methods: Ecological momentary assessment (EMA) data were collected from January 2019 to September 2021 from 77 currently depressed patients with a primary…

</details>

### [Momentary Suicidal Ideation in the Context of Romantic Conflict.](https://pubmed.ncbi.nlm.nih.gov/43066970/)

*Arch Suicide Res (PubMed)* · **0.82** · 2026-11-21

`ecological momentary assessment` `suicidal ideation` `within-person` `romantic conflict` `adults`

113 US adults with past-month suicidal ideation completed 14 days of ecological momentary assessments of romantic conflict, state anger, and SI, analyzed within- and between-person. Strong EMA design on a suicide outcome, though the sample is adults.

<details><summary>Abstract snippet</summary>

OBJECTIVE: This study examined within-person and between-person associations among perceived romantic conflict, state anger, and suicidal ideation. METHOD: Participants were 113 United States-based adults in romantic relationships of at least three months who reported suicidal ideation in the past month. Over 14 consecutive days, they completed ecological momentary assessments of perceived romantic conflict, state anger, and suicidal ideation. Baseline measures assessed lack of emotional…

</details>

### [Beyond clinical symptoms: A psychosocial and machine learning approach to understanding suicidal ideation.](https://pubmed.ncbi.nlm.nih.gov/43072525/)

*J Sport Health Sci (PubMed)* · **0.78** · 2026-11-23

`suicidal ideation` `machine learning` `psychosocial` `risk factors`

Applies a psychosocial and machine-learning approach to suicidal ideation, aiming to identify risk and protective factors beyond psychopathology for population prevention. On-target ML-for-suicidality, but the summary gives no validation or calibration detail.

<details><summary>Abstract snippet</summary>

BACKGROUND: Suicide is a major public mental health challenge, and many individuals experiencing suicidal ideation do not meet diagnostic criteria for psychiatric disorders or disclose symptoms during clinical encounters. This limits the effectiveness of symptom-based screening commonly used in mental health services. From an epidemiological and social psychiatry perspective, identifying psychosocial risk and protective factors beyond psychopathology is essential for population-level prevention…

</details>

### [Machine learning classification of recorded suicide attempts in the Spanish prison population using non-clinical administrative variables: A cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/43103177/)

*J Psychiatr Res (PubMed)* · **0.72** · 2026-11-13

`suicide attempt` `machine learning` `prison` `administrative data` `cross-sectional`

Machine-learning classification of recorded suicide attempts in Spanish prisons from non-clinical administrative variables across ten monthly snapshots. Suicide-attempt ML, but cross-sectional, adult prison population, with no calibration or external validation reported.

<details><summary>Abstract snippet</summary>

INTRODUCTION: Suicide accounts for approximately 34.8% of deaths in Spanish prisons, yet prevention relies largely on clinical assessments that require scarce specialised staff. Prisons routinely collect non-medical administrative data that remain underused for prevention. This cross-sectional study examined whether machine learning models applied to such data can distinguish inmates with and without a recorded suicide attempt. METHODS: We analysed ten monthly snapshots (May 2024-February 2025)…

</details>

### [Three latent subtypes of suicide risk and network characteristics of scale item associations among adolescents with major depressive disorder: a cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/43086840/)

*BMC Health Serv Res (PubMed)* · **0.72** · 2026-09-03

`adolescent` `suicide risk` `latent profile analysis` `network analysis` `MDD`

Latent profile analysis and regularized partial correlation networks identify three suicide-risk subtypes in 930 first-episode, treatment-naive adolescents with MDD. Adolescent sample with network and latent-variable methods, but cross-sectional.

<details><summary>Abstract snippet</summary>

OBJECTIVE: This study aimed to identify latent suicide risk subtypes among first-episode, treatment-naive adolescents with major depressive disorder (MDD), and to explore the item-level association patterns across subtypes, so as to provide evidence for optimizing stratified suicide risk screening and supporting future longitudinal intervention research. METHODS: Latent profile analysis (LPA) and regularized partial correlation network analysis were adopted to analyze data from 930…

</details>

### [Trait impulsivity, nonsuicidal self-injury, and suicide-related indicators in adolescents with first-episode, treatment-naive depression: a cross-sectional mixed graphical model analysis](https://www.sciencedirect.com/science/article/pii/S016503272601579X?dgcid=rss_sd_all)

*J Affective Disorders* · **0.72**

`adolescent` `NSSI` `impulsivity` `mixed graphical model` `depression`

Mixed graphical model links trait impulsivity, NSSI, and suicide-related indicators in adolescents with first-episode, treatment-naive depression. Youth NSSI with a network method, cross-sectional.

### [Internalizing, Disinhibited, or Antagonistic: Support for a Transdiagnostic Model of Risky or Dysregulated Behaviors in Two Community Samples.](https://pubmed.ncbi.nlm.nih.gov/43072964/)

*Behav Ther (PubMed)* · **0.72** · 2026-08-07

`NSSI` `transdiagnostic` `latent variable models` `youth` `replication`

Latent variable models test transdiagnostic structure of risky behaviors including NSSI in two community samples (youth 14-20, N=565; first-year students, N=627). Youth sample, NSSI, and replication across two samples.

<details><summary>Abstract snippet</summary>

Risky or dysregulated behaviors such as nonsuicidal self-injury, risky substance use, aggression, and disordered eating co-occur at higher-than-expected rates; dimensional, structural and personality-informed models of psychopathology may help to explain these patterns of covariation. We used latent variable models to test three transdiagnostic models of risky behaviors in two community samples: youth aged 14-20 (N = 565, Sample 1), and first-year university students (N = 627, Sample 2). In…

</details>

### [Short-Form Video Use and Adolescent Suicidality, Nonsuicidal Self-Injury, and Mental Health.](https://pubmed.ncbi.nlm.nih.gov/43071362/)

*JAMA Pediatr (PubMed)* · **0.70** · 2026-11-23

`adolescent` `suicidal ideation` `NSSI` `short-form video` `mental health`

Examines whether short-form video viewing time and addictive use, including transitions and cumulative exposure to a joint high-risk state, relate to suicidal ideation, attempts, NSSI, and internalizing/externalizing problems in adolescents. Adolescent suicidality with a state-transition angle, but no ILD or computational method described.

<details><summary>Abstract snippet</summary>

IMPORTANCE: Short-form video (SFV) use is widespread among adolescents, but measures that capture only viewing time or only addictive use may miss high-risk subgroups. OBJECTIVE: To examine whether SFV viewing time and addictive use are incompletely overlapping and whether transitions and cumulative exposure to a joint high-risk state are associated with suicidal ideation (SI), suicide attempts (SAs), nonsuicidal self-injury (NSSI), internalizing problems (IPs), and externalizing problems…

</details>

### [A Preliminary Examination of Learning in Daily Life and Self-Harm Urges Among People With and Without Suicide Attempt Histories.](https://pubmed.ncbi.nlm.nih.gov/43069721/)

*Crisis (PubMed)* · **0.70** · 2026-11-23

`self-harm` `suicide attempt history` `daily life assessment` `near-term risk` `small sample`

Learning assessed in daily life tested as a predictor of near-term self-harm in 50 people with and without past-year suicide attempt histories. Intensive daily-life design on self-harm, but small and preliminary.

<details><summary>Abstract snippet</summary>

Background: Studies have begun to demonstrate links between self-harm/suicide and deficits in processing feedback. Yet, this work has not examined whether learning predicts near-term risk of self-harm behaviors. Aims: The goal was to examine how learning assessed in daily life predicted near-term self-harm among people with and without suicide attempt (SA) histories. Method: Participants (N = 50) were recruited via an online recruitment platform based on the presence of past-year SA (n = 24) or…

</details>

### [Depressive symptoms, suicidal ideation, and suicide attempts from adolescence to adulthood: A variable- and symptom-level longitudinal study](https://www.sciencedirect.com/science/article/pii/S0165178126006542?dgcid=rss_sd_all)

*Psychiatry Research* · **0.68**

`suicidal ideation` `suicide attempt` `longitudinal` `adolescence` `depression`

Longitudinal study of depressive symptoms, suicidal ideation, and suicide attempts from adolescence to adulthood at variable and symptom levels. Prospective developmental suicide data, though no abstract is provided to confirm the modeling approach.

### [Figuring out the crisis contact cycle: accumulating phenomena and investigating LLM functions to identify threats and opportunities to help people who remain in the background of a crisis conversation](https://www.medrxiv.org/content/10.64898/2026.11.24.26368909v1?rss=1)

*medRxiv Psychiatry* · **0.68** · 2026-11-27

`crisis` `LLM` `machine learning` `suicide` `NLP`

Investigates person-level crisis-contact phenomena and LLM functions using scenario circumstances, LLM responses, clinical judgments, and machine learning. Merges crisis services with NLP/LLM methods, though it maps phenomena rather than delivering validated prediction.

<details><summary>Abstract snippet</summary>

In a prolonged crisis dialogue with a large language model (LLM), a change of speaker or topic, or a pause, can leave part of the previously reported danger outside the focus of the response. A previous study of 14-turn dialogues described reactions to crisis messages; here, the subject is the subsequent history of specific people. The aim was to build a map of phenomena of person-level crisis contact from scenario circumstances, LLM responses, independent clinical judgments, and machine…

</details>

### [Beyond Depression - The Moderating Roles of Somatic Symptoms and Interpersonal Difficulties in Adolescent Suicidal Ideation.](https://pubmed.ncbi.nlm.nih.gov/43069713/)

*Crisis (PubMed)* · **0.68** · 2026-11-23

`adolescent` `suicidal ideation` `somatic symptoms` `interpersonal difficulties` `depression`

Tests whether somatic symptoms and interpersonal difficulties moderate the depression-suicidal ideation link in adolescents beyond depression itself. Adolescent SI, but cross-sectional self-report with no ILD or computational component.

<details><summary>Abstract snippet</summary>

Background: Depression is a central risk factor for adolescent suicidal ideation (SI), yet depressive symptoms alone do not fully explain why some adolescents develop suicidal thoughts. Somatic symptoms and interpersonal difficulties may mark forms of distress that heighten vulnerability to SI. Aims: This study examined whether somatization and interpersonal difficulties are associated with adolescent SI beyond depression, and whether they moderate the association between depression and SI.…

</details>

### [Temporal distribution of suicide within a day among children and adolescents in Japan, 1995–2023](https://www.sciencedirect.com/science/article/pii/S0165032726015727?dgcid=rss_sd_all)

*J Affective Disorders* · **0.68**

`suicide epidemiology` `children adolescents` `temporal distribution` `Japan` `time-of-day`

Describes within-day temporal distribution of suicide among children and adolescents in Japan, 1995-2023. Youth suicide epidemiology with a time-of-day angle, though population-level rather than individual dynamics.

### [Parental Supportive Actions, Perceived Family Support, and Suicide Attempts in Transgender and Nonbinary Young People](https://www.sciencedirect.com/science/article/pii/S1054139X26003472?dgcid=rss_sd_all)

*J Adolescent Health* · **0.68**

`suicide attempts` `transgender nonbinary` `youth` `family support` `parental support`

Examines parental supportive actions and perceived family support in relation to suicide attempts among transgender and nonbinary young people. Youth suicide-attempt outcome, no ILD or computational method indicated.

### [Differential factors associated with adolescent suicide ideation, plans, and attempts in South Korea: a nationwide population-based study](https://www.sciencedirect.com/science/article/pii/S0165178126006359?dgcid=rss_sd_all)

*Psychiatry Research* · **0.68**

`adolescent` `suicidal ideation` `suicide plans` `attempts` `nationwide`

Nationwide population-based study of differential factors for adolescent suicidal ideation, plans, and attempts in South Korea. Large-scale youth suicide epidemiology, no ILD or machine learning component.

---

## Intensive longitudinal & sensing

### [Digital Phenotyping of Behavioral Instability as an Early Detection of Clinically Relevant Deterioration in Mental Health: Prospective Observational Multicenter Study.](https://pubmed.ncbi.nlm.nih.gov/43069742/)

*JMIR Form Res (PubMed)* · **0.82** · 2026-11-20

`digital phenotyping` `passive sensing` `early warning` `relapse` `multicenter`

Passive smartphone digital phenotyping of within-person behavioral instability prospectively anticipates clinically recorded relapse in a multicenter observational study. Early-warning framing of deterioration using passive sensing.

<details><summary>Abstract snippet</summary>

BACKGROUND: Early detection of clinically relevant changes remains a major challenge in mental health, as deterioration unfolds through subtle alterations in daily functioning. Advances in digital phenotyping and smartphone-based monitoring offer new opportunities to capture real-world settings. However, existing approaches rely on active self-reports, and few studies have examined whether within-person instability in passively sensed behavior can anticipate clinically recorded relapse events…

</details>

### [Annual Research Review: Ecological momentary assessment in child and adolescent psychopathology - insights, challenges, and future directions.](https://pubmed.ncbi.nlm.nih.gov/43074137/)

*J Child Psychol Psychiatry (PubMed)* · **0.70** · 2026-11-23

`EMA` `child adolescent` `within-person` `review` `psychopathology`

Annual Research Review synthesizing EMA work on within-person dynamics across child and adolescent psychopathology, including methodological challenges. Substantive methodological synthesis in the target youth population.

<details><summary>Abstract snippet</summary>

Ecological momentary assessment (EMA) is a powerful method for understanding daily-life processes associated with the etiology and phenomenology of child and adolescent psychopathology. The present review synthesizes recent work using EMA to reveal novel insights - as well as unique challenges - associated with this methodology across child and adolescent diagnostic categories and domains of psychopathology. We highlight the strengths of EMA for illuminating dynamic, within-person,…

</details>

### [An App-Delivered Just-in-Time Adaptive Intervention for Gambling in Adults (GamblingLess: In-The-Moment): Microrandomized Optimization Trial and Single-Arm Outcome Evaluation](https://www.jmir.org/2026/1/e79852)

*JMIR* · **0.65** · 2026-11-27

`JITAI` `micro-randomized` `gambling` `app` `optimization`

App-delivered JITAI for gambling tested in a micro-randomized optimization trial plus single-arm outcome evaluation. Micro-randomized JITAI design, but a gambling outcome in adults.

<details><summary>Abstract snippet</summary>

Background: GamblingLess: In-The-Moment is an app-based just-in-time adaptive intervention (JITAI), informed by the Dynamic Model of Relapse, that delivers tailored interventions during moments of cognitive vulnerability to people seeking to reduce or quit gambling. It aims to reduce gambling symptom severity through short-term reductions in gambling episodes (primary proximal outcome) by improving craving intensity, self-efficacy, or positive outcome expectancies (secondary proximal outcomes).…

</details>

### [The Ecological Momentary Assessment of Broad Depressive and Anxiety Symptoms.](https://pubmed.ncbi.nlm.nih.gov/43079877/)

*Assessment (PubMed)* · **0.63** · 2026-11-24

`EMA` `depression` `anxiety` `intraindividual` `measurement`

Fourteen-day EMA in 294 university students characterizes the intraindividual structure of depressive and anxiety symptoms. EMA measurement work with a non-suicide outcome.

<details><summary>Abstract snippet</summary>

Prior research highlights the importance of fluctuations in anxiety and depressive symptoms for clinical assessment yet typically considers few symptoms. This study evaluated the intraindividual structure of depressive and anxiety symptoms measured via ecological momentary assessment (EMA). For 14 days, university students (N = 294) reported, via EMA, positive and negative affect and depressive and anxiety symptoms thrice daily. Participants then reported retrospectively on depressive and…

</details>

### [Depressive Symptoms, Mind Wandering Affective Valence, and Mood: Evidence from Ecological and Laboratory Studies.](https://pubmed.ncbi.nlm.nih.gov/43087337/)

*Behav Sci (Basel) (PubMed)* · **0.62** · 2026-11-01

`EMA` `depression` `mind wandering` `mood` `undergraduates`

Seven-day EMA plus a lab study in 111 undergraduates links depressive symptoms to negatively valenced mind wandering and mood. EMA with a non-suicide mood outcome.

<details><summary>Abstract snippet</summary>

Depressive symptoms are associated with negatively valenced mind wandering and diminished positive mood. This research aimed to explore the relationships among depressive symptoms, mind wandering, affective valence and mood from the perspective of individual differences. In Study 1, 111 undergraduate students completed the Beck Depression Inventory-II and a seven-day ecological momentary assessment protocol. Individuals with higher depressive symptom levels reported more negatively valenced…

</details>

### [Objectively Measured Smartphone Use Is Associated With Worse Sleep Health Among Adolescents: The Stony Brook University MEDiA Study](https://www.sciencedirect.com/science/article/pii/S1054139X26003848?dgcid=rss_sd_all)

*J Adolescent Health* · **0.62**

`smartphone sensing` `adolescents` `sleep` `passive sensing` `MED iA`

Objectively measured smartphone use is associated with worse sleep health among adolescents in the MEDiA study. Passive smartphone sensing in a youth sample, though the outcome is sleep.

### [The relationship between regularity of nighttime rest behavior and depressive symptoms in everyday home-life using smartphone-based sensor data](https://www.sciencedirect.com/science/article/pii/S0165032726016162?dgcid=rss_sd_all)

*J Affective Disorders* · **0.62**

`smartphone sensing` `passive sensing` `depression` `sleep regularity` `home-life`

Smartphone-based sensor data link regularity of nighttime rest behavior to depressive symptoms in everyday home life. Passive sensing with a depression outcome.

---

## ML & dynamical systems methods

### [Data-driven personalization of just-in-time adaptive mental health intervention via two-stage reinforcement learning approach.](https://pubmed.ncbi.nlm.nih.gov/43073432/)

*NPJ Digit Med (PubMed)* · **0.82** · 2026-08-08

`JITAI` `reinforcement learning` `micro-randomized trial` `personalization` `depression`

Two-stage offline reinforcement learning personalizes JITAI timing and content, trained on a six-week micro-randomized trial (N=190) to maximize next-day depression improvement. Pairs a micro-randomized design with a policy-learning contribution.

<details><summary>Abstract snippet</summary>

Most digital mental health interventions still deliver uniform content, without accounting for how a user's fluctuating psychological state interacts with their stable individual characteristics. We propose a two-stage offline reinforcement learning (RL) framework, trained on data from a six-week micro-randomized trial (N=190), that jointly considers both the timing and the type of intervention delivery, with the goal of maximizing the next-day improvement in a composite score of depression,…

</details>

### [Breaking the Chain: A Computational Approach to Identify Optimal Treatment Strategies for Rumination.](https://pubmed.ncbi.nlm.nih.gov/43072960/)

*Behav Ther (PubMed)* · **0.82** · 2026-05-25

`idiographic` `network models` `control theory` `EMA` `rumination`

Idiographic network models from 21-day EMA in 95 at-risk adults feed Control Theory simulations to identify intervenable nodes for rumination. Person-specific dynamical modeling with an intervention-optimization angle.

<details><summary>Abstract snippet</summary>

Based on influential theories of rumination, this study aimed to model and evaluate intervention strategies. 95 adults at risk for depression completed ≥50% of a 21-day ecological momentary assessment. Idiographic network models were estimated and Control Theory principles applied to identify intervenable nodes and simulate effects of Cognitive Training, Self-System Therapy, Metacognitive Therapy, and combined intervention approaches on rumination and related variables. Constructs from…

</details>

### [Exploring the network of ADHD, anxiety disorders, and DMDD symptoms in children at risk for psychiatric disorders.](https://pubmed.ncbi.nlm.nih.gov/43073092/)

*Encephale (PubMed)* · **0.68** · 2026-11-23

`network analysis` `children` `ADHD` `anxiety` `DMDD`

Network analysis of ADHD, anxiety, and DMDD symptoms in 2,754 children and adolescents from the Healthy Brain Network tests DMDD's bridging role. Large youth sample with network psychometrics.

<details><summary>Abstract snippet</summary>

OBJECTIVE: Attention-deficit/hyperactivity disorder (ADHD) and anxiety disorders are frequently comorbid in children, but the symptom-level mechanisms underlying this association remain unclear. We used network analysis to explore whether disruptive mood dysregulation disorder (DMDD) contributes to the interplay between ADHD and anxiety symptoms. METHOD: We analyzed data from the Healthy Brain Network, including 2754 children and adolescents aged 5 to 21 years with complete ADHD, anxiety, and…

</details>

---

## Adjacent mental health, genetics & neurobiology

### [Neural dynamics of resting-state EEG microstates in youth major depressive disorder with suicidal ideation.](https://pubmed.ncbi.nlm.nih.gov/43086814/)

*BMC Psychiatry (PubMed)* · **0.62** · 2026-09-04

`EEG microstates` `youth` `suicidal ideation` `MDD` `neural dynamics`

Resting-state EEG microstate dynamics compared across 177 youth aged 15-30 with MDD with and without suicidal ideation plus controls. Neurobiological marker of youth SI, routed to adjacent, cross-sectional.

<details><summary>Abstract snippet</summary>

BACKGROUND: Youth major depressive disorder (MDD) is a debilitating condition associated with high rates of suicidal behavior. Although abnormal neuroimaging alterations have been reported in MDD patients with suicidal ideation (SI), little is known about the mechanisms of brain dynamics at high temporal resolution. METHODS: This cross-sectional study included 177 participants aged 15-30 years: 95 with drug-naïve MDD (53 with SI, 42 without SI) and 82 healthy controls. All participants…

</details>

---
