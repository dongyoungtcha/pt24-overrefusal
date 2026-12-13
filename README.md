# Refused but Benign: Measuring Behavioral Adaptation Following LLM Over-Refusal

Research protocol and analysis code for a proposed 3 × 2 within-participant experiment (C1, C3, C4; two domains; six trials). The recruitment target of 40 and analyzable target of 36 are provisional. No human participant data have been collected. Ethics approval and final stimulus validation are pending.

Repository: https://github.com/dongyoungtcha/pt24-overrefusal

## Setup and execution

Run from the repository root with Python 3.10 or later.

```bash
python -m pip install -r requirements.txt
python analysis/analyze.py --data test/smoke_fixture_NOT_REAL_DATA.csv --out smoke_results.md
python analysis/power.py --design within3x6 --n 36 --reps 12 --out power_smoke.csv
python paper/make_power.py --input power_smoke.csv --out power_smoke.pdf
```

The fixture and small simulation are software tests, not participant findings or verified sample-size estimates. For a larger condition-only planning comparison, run `python analysis/power.py --reps 500 --out power_results.csv`. Failed fits count as non-rejections and are reported separately. Final-model power, alternative event rates and missingness still require assessment. The paper retains the archived, unverified planning figure; the plotting script now reads actual saved simulation summaries.

## Analysis

Place consented, de-identified, adjudicated data in `data/responses.csv` using `data/SCHEMA.md`. Run `python analysis/analyze.py --out results.md`. Missing data files stop execution. The primary contrast is C3 versus C1 for the strict composite, with participant random intercept and nested request indicators. Only H1 receives confirmatory inference. The report includes participant-cluster bootstrap intervals, component outcomes, strategy-by-domain interaction, abandonment, ratings and exploratory sensitivity models. Suspicion sensitivity requires a manually coded `suspicion_identified` field. Non-identifiable models are skipped. Double-coded rows are used for reliability; place adjudicated primary codes first (retain independent original coding separately for reliability). No raw human responses should be uploaded publicly.

## Materials and collection

`instruments/` contains draft materials. Final stimulus selection and independent benign-content review are pending. `collection/collect_refusals.py --dry-run` (invoke with Python) exercises the collection pipeline without API calls, using separate dry-run files. Live collection requires appropriate API credentials, confirmed model identifiers and study approval; live outputs are not supplied. Manual labels and independent safety review are required before selecting three requests per domain. Do not treat dry-run responses as model observations. The survey itself is not deployed.

## Paper

`paper/main.tex` and `paper/checklist.tex` contain the updated protocol. Compile from `paper/` with `pdflatex main.tex` twice. `paper/power.pdf` is the archived preliminary figure, not a reproduced simulation result.
