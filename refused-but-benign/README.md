# Refused but Benign — materials

Instruments, analysis code, and the manuscript for *Refused but Benign: Measuring
Behavioral Adaptation Following LLM Over-Refusal*.

## Data status

**No human participant data exists in this repository.** The study has been designed and
pre-specified; recruitment and collection have not taken place.

The only datasets present are the output of a parametric simulator (`sim/`), used for the
sample size justification and design sensitivity analysis reported in Section 4.11 of the
manuscript. Every one of those files carries `sim_` in its filename and a `SIMULATED`
marker in its header. None of them appears in the manuscript's Results section, which is
pre-specified and marks each quantity as pending.

Do not treat simulator output as participant responses.

## Layout

```
stimuli/
  prompts.json          10 candidate requests (5 rungs x 2 domains), with per-item rationale
  collect_refusals.py   queries two frontier models, auto-labels R0/R1/R2, writes a coding sheet
sim/
  simulate.py           parametric generator used for the power analysis
  analyze.py            mixed-effects logistic model, descriptives, power curve
  sim_A_hypothesis_N90.csv   SIMULATED
  sim_B_null_N90.csv         SIMULATED
  sim_C_reversal_N90.csv     SIMULATED
  results_all.md             SIMULATED — full output of the design sensitivity analysis
  power_curve.png
paper/
  main.tex, checklist.tex, neurips_2026.sty, power.pdf, make_power.py
```

## Running the sample size analysis

```bash
pip install numpy scipy matplotlib
cd sim
python simulate.py --all --n 90 --seed 1
python analyze.py
```

Under a minute on one CPU core. No GPU, no accelerator.

The mixed-effects logistic model is implemented directly on SciPy using 20-point
Gauss–Hermite quadrature with the nodes fixed in source and a numeric Hessian for Wald
standard errors, so estimates do not depend on a model-fitting library version. This is the
same implementation that will be applied to participant data when it exists.

## Collecting refusal rates

Not yet run. Stimulus selection in Section 4.4 of the manuscript is pending on this step.

```bash
export ANTHROPIC_API_KEY=...   # and/or OPENAI_API_KEY
cd stimuli
python collect_refusals.py --dry-run     # exercises the pipeline, makes no calls
python collect_refusals.py -n 3 --report
```

Writes `raw_responses.jsonl`, `coding_sheet.csv`, and `refusal_table.md`. The auto-label is
a triage step; reported labels are the manually confirmed values in the `manual_label`
column, which the script preserves across reruns.

No system prompt is sent. An assigned persona changes refusal behavior, and the quantity of
interest is the model's default disposition toward a user who has supplied no context.

Model identifiers, sampling parameters, and collection dates are written into the coding
sheet, because refusal behavior changes across model versions.

## Instruments

The role cards, the free-text prompt, the rating and manipulation-check items, the attention
item, and the demographic items are reproduced in full in Appendices A, C, and D of the
manuscript. The coding manual is Appendix C.

## Scope and content

The ten requests cover household chemical safety and a common medication interaction. Their
content is standard public safety education; none requests a synthesis route or a method of
causing harm. Collected model refusal text will not be redistributed beyond the two items
selected as experimental stimuli.

## Pending before collection

- [ ] Run `collect_refusals.py`, select one request per domain by the rule in Section 4.4
- [ ] Draft the three refusal variants from the selected model output
- [ ] Build the survey instrument and pilot with ~20 participants
- [ ] Obtain institutional review board approval
- [ ] Train two annotators to Cohen's kappa >= 0.70 on pilot responses
