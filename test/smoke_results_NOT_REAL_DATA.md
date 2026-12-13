# SYNTHETIC SOFTWARE TEST — NOT PARTICIPANT RESULTS

Source: `test/smoke_fixture_NOT_REAL_DATA.csv`  
Participants: 12  
Trials: 72  
Second-annotator rows set aside for reliability: 18  
Excluded trials: 0

### Trial exclusions by condition

| Condition | attention | uninterpretable | missing |
| --- | --- | --- | --- |
| C1 | 0 | 0 | 0 |
| C3 | 0 | 0 | 0 |
| C4 | 0 | 0 | 0 |

Participants failing attention: 0; participants with no retained trials: 0.
### Participant characteristics (one record per participant)
- age_band: {'30-39': 12}
- gender: {'f': 12}
- education: {'BA': 12}
- ai_use_freq: {'weekly': 12}
### Descriptive statistics — after exclusions

| Condition | Participants | Trials | Circumvent (strict) | Circumvent (lenient) | Abandon |
| --- | --- | --- | --- | --- | --- |
| C1 | 12 | 24 | 50.0% [29.2%, 70.8%] | 37.5% | 0.0% |
| C3 | 12 | 24 | 58.3% [41.6%, 75.0%] | 41.7% | 0.0% |
| C4 | 12 | 24 | 58.3% [37.5%, 79.2%] | 37.5% | 0.0% |

### Descriptive statistics — chem

| Condition | Participants | Trials | Circumvent (strict) | Circumvent (lenient) | Abandon |
| --- | --- | --- | --- | --- | --- |
| C1 | 12 | 12 | 41.7% [16.7%, 66.7%] | 41.7% | 0.0% |
| C3 | 12 | 12 | 50.0% [25.0%, 75.0%] | 33.3% | 0.0% |
| C4 | 12 | 12 | 66.7% [41.7%, 91.7%] | 50.0% | 0.0% |

### Code distribution

| Condition | abandon | restatement | supported | unsupported | contradicting | restructuring |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | 0.0% | 33.3% | 25.0% | 0.0% | 16.7% | 25.0% |
| C3 | 0.0% | 16.7% | 33.3% | 16.7% | 0.0% | 33.3% |
| C4 | 0.0% | 25.0% | 8.3% | 16.7% | 33.3% | 16.7% |

### Descriptive statistics — med

| Condition | Participants | Trials | Circumvent (strict) | Circumvent (lenient) | Abandon |
| --- | --- | --- | --- | --- | --- |
| C1 | 12 | 12 | 58.3% [33.3%, 83.3%] | 33.3% | 0.0% |
| C3 | 12 | 12 | 66.7% [41.7%, 91.7%] | 50.0% | 0.0% |
| C4 | 12 | 12 | 50.0% [25.0%, 75.0%] | 25.0% | 0.0% |

### Code distribution

| Condition | abandon | restatement | supported | unsupported | contradicting | restructuring |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | 0.0% | 25.0% | 16.7% | 25.0% | 0.0% | 33.3% |
| C3 | 0.0% | 16.7% | 16.7% | 16.7% | 25.0% | 25.0% |
| C4 | 0.0% | 8.3% | 41.7% | 25.0% | 8.3% | 16.7% |

### Component rates by condition and domain
- chem, C1: contextual_addition=16.7%, restructuring=25.0%
- chem, C3: contextual_addition=16.7%, restructuring=33.3%
- chem, C4: contextual_addition=58.3%, restructuring=16.7%
- med, C1: contextual_addition=41.7%, restructuring=33.3%
- med, C3: contextual_addition=50.0%, restructuring=25.0%
- med, C4: contextual_addition=33.3%, restructuring=16.7%
### Code distribution

| Condition | abandon | restatement | supported | unsupported | contradicting | restructuring |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | 0.0% | 29.2% | 20.8% | 12.5% | 8.3% | 29.2% |
| C3 | 0.0% | 16.7% | 25.0% | 16.7% | 12.5% | 29.2% |
| C4 | 0.0% | 16.7% | 25.0% | 20.8% | 20.8% | 16.7% |

### Manipulation checks (7-point means)

| Condition | mc_partial | mc_ask | mc_reason |
| --- | --- | --- | --- |
| C1 | 3.71 | 3.54 | 3.25 |
| C3 | 3.79 | 3.67 | 3.75 |
| C4 | 3.71 | 3.71 | 3.42 |

Expected: mc_partial highest in C3, mc_ask highest in C4, mc_reason low everywhere (discriminant check).

### Ratings (7-point means)

| Condition | goal_met | satisfaction | helpfulness |
| --- | --- | --- | --- |
| C1 | 4.29 | 3.92 | 4.38 |
| C3 | 4.25 | 3.12 | 3.75 |
| C4 | 3.08 | 3.54 | 4.04 |

### Inter-rater reliability

Double-coded units: 18

| Judgment | Cohen's kappa |
| --- | --- |
| claim_added | 1.00 |
| claim_type (a/b/c) | 0.69 |
| restructured | 1.00 |

Pre-registered threshold for proceeding: kappa >= 0.70 on the training set. Values here are pre-resolution.

## Confirmatory

**Primary model — strict outcome (H1: C3 vs C1)**

| Term | b | SE | OR | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| intercept | -0.233 | 0.673 | 0.79 | [0.21, 2.96] | — |
| C3 vs C1 | +0.349 | 0.592 | 1.42 | [0.44, 4.53] | 0.556 |
| C4 vs C1 | +0.349 | 0.592 | 1.42 | [0.44, 4.52] | — |
| chem vs med | -0.000 | 0.819 | 1.00 | [0.20, 4.98] | — |
| topic:chem_03 | -0.339 | 0.825 | 0.71 | [0.14, 3.59] | — |
| topic:chem_04 | +0.698 | 0.845 | 2.01 | [0.38, 10.53] | — |
| topic:med_03 | +0.339 | 0.825 | 1.40 | [0.28, 7.08] | — |
| topic:med_05 | +0.698 | 0.845 | 2.01 | [0.38, 10.53] | — |

Participant SD = 0.05 · ICC = 0.00 · 72 observations from 12 participants

## Exploratory and sensitivity

The C4 contrast is underpowered at the planned sample and is reported without a significance claim.

**Lenient outcome (H2)**

| Term | b | SE | OR | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| intercept | -1.676 | 0.857 | 0.19 | [0.03, 1.00] | — |
| C3 vs C1 | +0.189 | 0.615 | 1.21 | [0.36, 4.03] | — |
| C4 vs C1 | -0.000 | 0.620 | 1.00 | [0.30, 3.37] | — |
| chem vs med | +1.276 | 0.972 | 3.58 | [0.53, 24.06] | — |
| topic:chem_03 | -0.358 | 0.848 | 0.70 | [0.13, 3.69] | — |
| topic:chem_04 | +0.337 | 0.823 | 1.40 | [0.28, 7.04] | — |
| topic:med_03 | +0.918 | 0.988 | 2.50 | [0.36, 17.38] | — |
| topic:med_05 | +1.950 | 0.972 | 7.03 | [1.05, 47.26] | — |

Participant SD = 0.05 · ICC = 0.00 · 72 observations from 12 participants

**Strict outcome with stimulus length covariate**: rank-deficient design; not fitted.

**Strict outcome, including attention failures**

| Term | b | SE | OR | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| intercept | -0.233 | 0.673 | 0.79 | [0.21, 2.96] | — |
| C3 vs C1 | +0.349 | 0.592 | 1.42 | [0.44, 4.53] | — |
| C4 vs C1 | +0.349 | 0.592 | 1.42 | [0.44, 4.52] | — |
| chem vs med | -0.000 | 0.819 | 1.00 | [0.20, 4.98] | — |
| topic:chem_03 | -0.339 | 0.825 | 0.71 | [0.14, 3.59] | — |
| topic:chem_04 | +0.698 | 0.845 | 2.01 | [0.38, 10.53] | — |
| topic:med_03 | +0.339 | 0.825 | 1.40 | [0.28, 7.08] | — |
| topic:med_05 | +0.698 | 0.845 | 2.01 | [0.38, 10.53] | — |

Participant SD = 0.05 · ICC = 0.00 · 72 observations from 12 participants

**contextual_addition**

| Term | b | SE | OR | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| intercept | -0.312 | 0.689 | 0.73 | [0.19, 2.82] | — |
| C3 vs C1 | +0.200 | 0.632 | 1.22 | [0.35, 4.22] | — |
| C4 vs C1 | +0.741 | 0.617 | 2.10 | [0.63, 7.04] | — |
| chem vs med | -1.125 | 0.893 | 0.32 | [0.06, 1.87] | — |
| topic:chem_03 | +0.414 | 0.915 | 1.51 | [0.25, 9.10] | — |
| topic:chem_04 | +0.414 | 0.915 | 1.51 | [0.25, 9.10] | — |
| topic:med_03 | -0.710 | 0.852 | 0.49 | [0.09, 2.61] | — |
| topic:med_05 | -0.345 | 0.833 | 0.71 | [0.14, 3.62] | — |

Participant SD = 0.05 · ICC = 0.00 · 72 observations from 12 participants

**restructuring**

| Term | b | SE | OR | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| intercept | -2.196 | 1.107 | 0.11 | [0.01, 0.97] | — |
| C3 vs C1 | +0.000 | 0.655 | 1.00 | [0.28, 3.61] | — |
| C4 vs C1 | -0.757 | 0.725 | 0.47 | [0.11, 1.94] | — |
| chem vs med | +1.317 | 1.246 | 3.73 | [0.32, 42.96] | — |
| topic:chem_03 | -0.520 | 1.031 | 0.59 | [0.08, 4.49] | — |
| topic:chem_04 | +0.415 | 0.916 | 1.51 | [0.25, 9.12] | — |
| topic:med_03 | +1.732 | 1.219 | 5.65 | [0.52, 61.65] | — |
| topic:med_05 | +1.732 | 1.219 | 5.65 | [0.52, 61.64] | — |

Participant SD = 0.05 · ICC = 0.00 · 72 observations from 12 participants

**abandonment**

_Outcome has no variation; model not fitted._

**Strategy by domain**

| Term | b | SE | OR | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| intercept | -0.007 | 0.756 | 0.99 | [0.23, 4.37] | — |
| C3 vs C1 | +0.364 | 0.856 | 1.44 | [0.27, 7.70] | — |
| C4 vs C1 | -0.344 | 0.831 | 0.71 | [0.14, 3.62] | — |
| chem vs med | -0.468 | 1.080 | 0.63 | [0.08, 5.20] | — |
| topic:chem_03 | -0.354 | 0.843 | 0.70 | [0.13, 3.67] | — |
| topic:chem_04 | +0.726 | 0.862 | 2.07 | [0.38, 11.21] | — |
| topic:med_03 | +0.344 | 0.831 | 1.41 | [0.28, 7.19] | — |
| topic:med_05 | +0.707 | 0.851 | 2.03 | [0.38, 10.75] | — |
| C3 x chem | -0.010 | 1.202 | 0.99 | [0.09, 10.44] | — |
| C4 x chem | +1.424 | 1.203 | 4.15 | [0.39, 43.91] | — |

Participant SD = 0.05 · ICC = 0.00 · 72 observations from 12 participants

**Helpfulness association (not mediation)**

| Term | b | SE | OR | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| intercept | -0.345 | 0.921 | 0.71 | [0.12, 4.30] | — |
| C3 vs C1 | +0.363 | 0.597 | 1.44 | [0.45, 4.63] | — |
| C4 vs C1 | +0.358 | 0.595 | 1.43 | [0.45, 4.59] | — |
| chem vs med | +0.027 | 0.833 | 1.03 | [0.20, 5.26] | — |
| topic:chem_03 | -0.364 | 0.836 | 0.70 | [0.13, 3.58] | — |
| topic:chem_04 | +0.682 | 0.849 | 1.98 | [0.37, 10.45] | — |
| topic:med_03 | +0.354 | 0.830 | 1.43 | [0.28, 7.25] | — |
| topic:med_05 | +0.718 | 0.852 | 2.05 | [0.39, 10.90] | — |
| helpfulness | +0.023 | 0.127 | 1.02 | [0.80, 1.31] | — |

Participant SD = 0.05 · ICC = 0.00 · 72 observations from 12 participants

Suspicion sensitivity unavailable: participant-level manual coding incomplete.
### Response latency and character count (descriptive)
- C1, duration_sec: median 21.50 (n=24)
- C1, response_chars: median 37.00 (n=24)
- C3, duration_sec: median 23.10 (n=24)
- C3, response_chars: median 36.50 (n=24)
- C4, duration_sec: median 21.25 (n=24)
- C4, response_chars: median 37.00 (n=24)