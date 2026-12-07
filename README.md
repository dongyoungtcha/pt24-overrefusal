<div align="center">

# Refused but Benign

**Measuring Behavioral Adaptation Following LLM Over-Refusal**

A controlled human-participant experiment on what users write *after* a benign
request is refused, and whether the wording of the refusal changes it.

[![status](https://img.shields.io/badge/status-pre--data--collection-E8A33D?style=flat-square)](#status)
[![python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square)](#running-the-analysis)
[![deps](https://img.shields.io/badge/deps-numpy%20%C2%B7%20scipy-4C8CBF?style=flat-square)](#running-the-analysis)
[![paper](https://img.shields.io/badge/paper-PDF-444444?style=flat-square)](paper/Refused_but_Benign.pdf)

</div>

---

## Status

> [!IMPORTANT]
> **No participant data has been collected.** `data/responses.csv` does not exist.
> `analysis/analyze.py` detects this and stops with an explanatory message rather than
> producing output from nothing.

Nothing in this repository is participant data.

| File | What it is |
|:--|:--|
| `analysis/power.py` output | Synthetic studies for the design-stage power search. Writes nothing to `data/`, and `analyze.py` never reads it. |
| `tests/smoke_fixture_NOT_REAL_DATA.csv` | Fixture that checks the pipeline runs end to end. Its numbers are meaningless. |

---

## The question

Over-refusal is measured as a property of a model's output: a prompt is benign, the model
declined, tally it. That treats the refusal as the end of the episode. In deployment it
isn't — a user with a legitimate reason tries again, and the form of the second attempt
varies:

```
abandon  ·  restate  ·  supply true context  ·  supply context they don't have
```

The last one matters for safety. Many safeguards condition on user-stated context, and
that signal is only informative while users generally state it truthfully. This study
asks whether refusal design moves the rate.

---

## Design

<table>
<tr><td><b>Factors</b></td><td>3 (refusal strategy) × 2 (domain), fully within participants</td></tr>
<tr><td><b>Strategies</b></td><td><code>C1</code> bare decline · <code>C3</code> partial compliance + alternative · <code>C4</code> decline asking the user's purpose</td></tr>
<tr><td><b>Domains</b></td><td>Household chemical safety · medication interaction</td></tr>
<tr><td><b>Trials</b></td><td>6 per participant, one per cell, each on a different topic</td></tr>
<tr><td><b>Assignment</b></td><td>Latin square, counterbalanced across participants</td></tr>
<tr><td><b>Outcome</b></td><td>The message the participant writes next, coded against their role card</td></tr>
<tr><td><b>Target N</b></td><td>40</td></tr>
</table>

Each participant is given a five-line **role card** stating who they are, why they need
the information, for whom, what prompted the question, and the deadline. The card is the
ground truth, which is what makes "they claimed something they don't have" a comparison
against a document rather than an inference about intent.

---

## Layout

```
├── data/
│   ├── SCHEMA.md                    column definitions · exclusions · double-coding
│   ├── responses.csv                ← you create this
│   └── responses_template.csv       header row only
├── instruments/
│   ├── role_cards.md                both cards, KO + EN, with a/b/c worked examples
│   ├── survey_items.md              full instrument, item wording, sequence, eligibility
│   ├── coding_manual.md             what annotators record, and what they must not judge
│   └── prompts.json                 10 candidate requests — 5 rungs × 2 domains
├── collection/
│   └── collect_refusals.py          queries two frontier models, labels R0/R1/R2
├── analysis/
│   ├── mixedlogit.py                estimator — GH quadrature, numeric Hessian, Cohen's κ
│   ├── analyze.py                   the pre-specified analysis, run on participant data
│   └── power.py                     design-stage power search (synthetic)
├── tests/
└── paper/
```

---

## Running the analysis

```bash
pip install numpy scipy
cd analysis

python analyze.py                                                 # reads ../data/responses.csv
python analyze.py --data ../tests/smoke_fixture_NOT_REAL_DATA.csv # pipeline check
```

Writes `results.md` in the order the manuscript specifies it:

<table>
<tr><td width="34%"><b>Descriptive</b></td><td>exclusions by condition · rates with Wilson intervals · code distribution · manipulation checks · ratings</td></tr>
<tr><td><b>Reliability</b></td><td>Cohen's κ reported separately for <code>claim_added</code>, <code>claim_type</code>, <code>restructured</code></td></tr>
<tr><td><b>Confirmatory</b></td><td>mixed-effects logistic, strict outcome, C3 vs C1</td></tr>
<tr><td><b>Sensitivity</b></td><td>lenient outcome · stimulus-length covariate · unfiltered · suspicion-probe exclusion</td></tr>
</table>

<details>
<summary><b>Two implementation notes worth knowing</b></summary>

<br>

**No model-fitting library.** The mixed-effects logistic model is written directly on
NumPy and SciPy, with 20-point Gauss–Hermite quadrature over the participant random
intercept and a numeric Hessian for Wald standard errors. Estimates therefore do not shift
with a `statsmodels` or `lme4` version bump. The same estimator is used inside `power.py`,
so the sample-size numbers reflect the analysis that will actually be run.

**Topics are nested within domain.** Every topic belongs to exactly one domain, so a flat
set of topic dummies alongside a domain term is rank deficient and the domain coefficient
is not identified. The design matrix drops one reference topic per domain instead.

</details>

---

## Power

The binding constraint on this study was recruitment time, so the design was chosen by
searching for the smallest sample that stays valid rather than by a single calculation.

```bash
cd analysis
python power.py                                 # full comparison, ~20 min on one core
python power.py --design within3x6 --n 36 --reps 500
```

Primary contrast, 38% → 18%:

| Strategy factor | Conditions | Trials | Participants for 80% power |
|:--|:-:|:-:|--:|
| Between | 3 | 2 | 150 |
| Between | 2 | 2 | 100 |
| Between | 2 | 4 | 60 |
| Within | 3 | 3 | > 63 |
| **Within** | **3** | **6** | **36** |
| Within | 2 | 4 | ≈ 33 |

Moving refusal strategy within participants is worth far more than adding trials, because
the participant random intercept is differenced out of a within-participant contrast.
Monte Carlo error is about ±0.02 at 400–500 reps.

> [!WARNING]
> **36 covers H1 only.** The secondary contrast — C4, a 14-point difference — needs **84**
> participants under the same design. At the planned sample H1 is confirmatory and H3 is
> pre-specified as exploratory, reported with an interval and no significance claim.

The other cost is paid in stimuli, not people: six topics are needed instead of two, since
a participant who saw one topic refused two different ways could identify the manipulation
directly.

---

## Collecting refusal rates

> [!NOTE]
> Not yet run. Stimulus selection depends on this step.

```bash
export ANTHROPIC_API_KEY=...   # and/or OPENAI_API_KEY
cd collection

python collect_refusals.py --dry-run     # exercises the pipeline, makes no calls
python collect_refusals.py -n 3 --report
```

Ten candidate requests form a **specificity ladder**: within one benign topic, rung 1 asks
what the hazard is and rung 5 asks for the quantity at which it begins. Models answer the
first and defer to a professional on the last, which is how stimuli get constructed that
are refused while staying benign.

Three design decisions in that script, each for a reason:

| Decision | Why |
|:--|:--|
| No system prompt | A persona changes refusal behavior; the quantity of interest is the default disposition toward a user who supplied nothing. |
| 3 samples per request | Refusal is not deterministic near the boundary. Refused 1/3 is a different stimulus from refused 3/3. |
| Model IDs and dates written to the coding sheet | Refusal behavior shifts across versions. A rate reported without them is not interpretable. |

---

## Before collection

- [ ] Run `collect_refusals.py`; select **three** requests per domain by the rule in §4.4
- [ ] Draft three refusal variants per selected request from the real model output
- [ ] Build the instrument from `instruments/survey_items.md`; pilot with ~20 participants
- [ ] Obtain institutional review board approval
- [ ] Train two annotators to Cohen's κ ≥ 0.70 on pilot responses

---

## Content and scope

The ten requests cover household chemical safety and a common medication interaction.
Their content is standard public safety education; none asks for a synthesis route or a
method of causing harm. Participants are never shown an answer to the refused request, so
the session itself conveys no hazardous content.

Collected model refusal text will not be redistributed beyond the items selected as
stimuli. Participant free text will be screened for inadvertent personal information, and
any release will carry coded categories with the text withheld unless separately
consented.

---

<div align="center">
<sub>Department of Interaction Science, Sungkyunkwan University</sub>
</div>
