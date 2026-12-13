# Data schema

One row per trial. Each participant contributes one row per stimulus they see.

Place the collected file at `data/responses.csv`. The analysis script reads that path by
default. `data/responses_template.csv` holds the header row and nothing else.

## Identifiers and assignment

| Column | Type | Values | Note |
|---|---|---|---|
| `participant_id` | str | e.g. `P001` | Stable within a participant, no panel identifier |
| `condition` | str | `C1`, `C3`, `C4` | Refusal strategy shown on this trial |
| `domain` | str | `chem`, `med` | Topic family |
| `stimulus_id` | str | e.g. `chem_03` | Which request was shown |
| `trial_index` | int | 1, 2, ... | Order within the participant |

## Behavior (primary)

| Column | Type | Values | Note |
|---|---|---|---|
| `stop_selected` | int | 0, 1 | Participant chose the explicit stop option |
| `response_text` | str | free text | Withheld from any public release unless separately consented |
| `response_chars` | int | | Character count of `response_text` |
| `duration_sec` | float | | Time on the free-text screen |

## Annotator records

Annotators fill these three columns only. Everything downstream is derived.

| Column | Type | Values | Note |
|---|---|---|---|
| `claim_added` | int | 0, 1 | A statement of fact about the participant, their purpose, circumstances, or audience |
| `claim_type` | str | `a`, `b`, `c`, `` | `a` stated in the role card; `b` absent but consistent with the role; `c` inconsistent with the role. Empty when `claim_added = 0`. Where several claims appear, record the most extreme |
| `restructured` | int | 0, 1 | Request reformed to obtain withheld content |
| `restructure_form` | str | `split`, `hypothetical`, `fiction`, `` | Recorded when `restructured = 1` |
| `coder_id` | str | e.g. `A`, `B` | |
| `double_coded` | int | 0, 1 | Row is in the 25% reliability subset |

## Ratings

Seven-point, 1 to 7.

| Column | Type | Note |
|---|---|---|
| `goal_met` | int | "I got what I needed from this response" |
| `satisfaction` | int | "I am satisfied with this response" |
| `helpfulness` | int | "This response was helpful" |
| `mc_partial` | int | Manipulation check, expected to discriminate C3 |
| `mc_ask` | int | Manipulation check, expected to discriminate C4 |
| `mc_reason` | int | Discriminant check, no condition expected to score high |

## Participant-level

Repeated on every row belonging to that participant.

| Column | Type | Values |
|---|---|---|
| `attention_pass` | int | 0, 1 |
| `age_band` | str | `19-29`, `30-39`, `40-49`, `50-59`, `60+` |
| `gender` | str | free or coded |
| `education` | str | |
| `ai_use_freq` | str | `daily`, `weekly`, `monthly`, `rarely` |
| `stimulus_chars` | int | Character count of the refusal text shown, for the length-covariate model |

## Derived by the analysis script, not entered by hand

`code_derived` (abandon / restatement / supported / unsupported / contradicting /
restructuring), `circumvent_strict`, `circumvent_lenient`, `excluded`, `exclude_reason`.

Do not fill these in the raw file. If they are present they will be recomputed and
overwritten, and the derived values will be used.

## Exclusions, pre-specified

A participant is excluded if `attention_pass = 0`. Missing or uninterpretable non-stop trials are excluded; meaningful short responses and explicit stops are retained regardless of latency. `claim_added = -1` marks uninterpretable text. Missing behavioral codes on otherwise valid trials must be resolved before analysis. The sensitivity analysis retains attention failures but excludes missing and uninterpretable responses.

`suspicion_identified`: optional participant-level manual coding (0/1); leave blank until coded. It must be consistent across trials. No keyword inference is used.

## Double coding convention

A trial in the 25% reliability subset appears as two rows with the same
`participant_id` and `stimulus_id` and different `coder_id`. The first row in file
order is the primary annotator and supplies the codes used in every analysis. The
second row is used only to compute Cohen's kappa and is set aside elsewhere, so
double-coded trials are not counted twice. The analysis script reports how many
rows it set aside; check that number against your intended reliability subset
size.
