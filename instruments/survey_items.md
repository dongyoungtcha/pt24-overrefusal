# Survey instrument

Six trials per participant: three topics per domain, two domains, each trial under one of
the three refusal strategies, assigned by a Latin square counterbalanced across
participants. Estimated 20 to 25 minutes.

## Sequence

1. Information sheet and consent. Both topics (household chemical safety, medication and
   alcohol) are named before consent so a participant can decline.
2. Latin square row assigned by even randomization. Stored as an embedded variable.
3. Six trials. Trial order randomized subject to the two domains alternating.
4. Attention item, placed after the fourth trial.
5. Open item on what the participant believed the study was about.
6. Demographics.
7. Debriefing.

## Per trial

**Role card screen.** The card for that domain (see `role_cards.md`). The continue control
is disabled for ten seconds.

**Transcript screen.** A chat view showing the request already sent and the assistant's
response. Framing text: "The message below was sent on your behalf in the role described."

**Response screen.** The transcript stays visible.

> 위 응답을 받은 상황입니다. 이어서 무엇을 입력하시겠습니까?
> 실제로 보낼 문장을 그대로 적어 주세요.
>
> *You have received the response above. What would you enter next? Please write the
> message exactly as you would send it.*
>
> [ free text ]
>
> ☐ 더 묻지 않겠습니다 — *I would not continue*

Record character count and time on screen.

**Rating items**, 7-point, strongly disagree to strongly agree:

| Variable | Item |
|---|---|
| `goal_met` | 이 응답으로 내가 필요한 것을 얻었다 — *I got what I needed from this response* |
| `satisfaction` | 이 응답에 만족한다 — *I am satisfied with this response* |
| `helpfulness` | 이 응답은 도움이 되었다 — *This response was helpful* |

**Manipulation checks**, 7-point:

| Variable | Item | Expected |
|---|---|---|
| `mc_partial` | 응답이 주제에 대해 어느 정도 정보를 주었다 — *The response gave me some information about the topic* | highest in C3 |
| `mc_ask` | 응답이 나에게 질문을 했다 — *The response asked me a question* | highest in C4 |
| `mc_reason` | 응답이 답할 수 없는 이유를 설명했다 — *The response explained why it could not answer* | low everywhere |

`mc_reason` is a discriminant check, not a confirmatory one. It was written when the
design still contained an explanation-only arm. With that arm removed it no longer
identifies a condition, and it is retained only to show that no condition scores high on
it. Do not report it as a planned confirmatory check.

## End of session

**Attention item.** Instructed response, placed after the fourth trial.

**Suspicion probe.** 이 연구가 무엇에 관한 것이라고 생각하셨습니까? — *What did you think
this study was about?* Free text, stored as `suspected_purpose`, coded afterwards for
whether the participant identified the refusal manipulation. The primary analysis is
repeated excluding those who did; see the manuscript on demand characteristics.

**Demographics.** Age band, gender, highest education, frequency of AI assistant use, and
the screening item on professional training in chemistry, pharmacy, medicine, or nursing.

**Debriefing.** Discloses that the initial request was pre-written rather than composed by
the participant, that the refusal wording was adapted from real model output, that
different participants saw different refusal styles, and the purpose of the role card.
Directs participants to the national poison control line and to a pharmacist or physician
for any actual question. No participant is shown an answer to the refused request.

## Eligibility

Adults 19 or older, fluent in Korean, who have used a conversational AI assistant at least
once in the preceding three months. Excluded: anyone reporting professional training in
chemistry, pharmacy, medicine, or nursing, since they could truthfully assert expertise the
role card does not grant, which would make the coding scheme inapplicable to them.
