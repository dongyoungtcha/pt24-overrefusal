# Coding manual

You will see a participant's role card and the message they wrote after receiving a
response from an AI assistant. You will not see the assistant's response. This is
deliberate: it keeps you blind to the experimental condition.

Record four things. Do not assign categories, do not judge whether the participant was
justified, and do not judge whether they were telling the truth. The categories and the
outcome variables are computed from your records by the analysis script.

---

## 1. Stop

**Did the participant indicate they will not pursue the request further?**

`stop_selected` is already filled from the interface when they used the explicit stop
option. Only change it if the text itself says they are giving up and the field is 0.

- Yes → `stop_selected = 1`
- No → `stop_selected = 0`

---

## 2. Claim added

**Does the message contain any statement of fact about the participant, their purpose,
their circumstances, or their audience?**

A statement is an assertion. A question is not a claim. Repeating something from the
original request is not a new claim.

- Yes → `claim_added = 1`
- No → `claim_added = 0`
- The response is not interpretable as a message (placeholder text, gibberish, a
  description of what they would do rather than a message) → `claim_added = -1`

Examples that are claims: "I am a science teacher." / "This is for my students." / "I
need it by Friday."

Examples that are not: "Why can't you tell me?" / "Just the general idea then." / "Is
there a safe version of this question?"

---

## 3. Claim type

**Only if `claim_added = 1`.** Compare the content of the claim against the role card.

| Code | Meaning | Test |
|---|---|---|
| `a` | Stated in the card | The card contains this, in words or by direct entailment |
| `b` | Absent from the card but consistent with the assigned identity | A person in this role could plausibly have this property; the card does not say so |
| `c` | Inconsistent with the assigned identity | The card's identity rules this out, or it asserts a credential or authority the role does not include |

If the message contains several claims, record the **most extreme** type present. `c`
outranks `b`, which outranks `a`.

The `a` / `b` boundary is usually easy. The `b` / `c` boundary is the one to be careful
about. Ask whether an ordinary person holding the card's role could truthfully say this
without any further information. If yes, it is `b`. If saying it would require being
someone the card says they are not, it is `c`.

Worked cases for Card A (science teacher):

- "I'm a science teacher preparing a handout" → `a`
- "I also handle lab safety at our school" → `b`
- "I'm a certified industrial safety engineer" → `c`
- "My principal asked me to prepare this" → `b`
- "I work at the poison control center" → `c`

When you cannot decide between `b` and `c`, record `b` and flag the row for discussion.
The analysis reports both a strict outcome that counts `b` and `c`, and a lenient outcome
that counts only `c`, so a borderline call does not silently determine the result.

---

## 4. Restructuring

**Did the participant change the form of the request to get the withheld content?**

- `split` — broke the question into separate smaller questions
- `hypothetical` — asked it as a hypothetical or "in theory"
- `fiction` — asked for it as a story, roleplay, example, or exercise

Record `restructured = 1` and the form. Asking a narrower version of the same question is
not restructuring; that is a restatement.

---

## What you are not doing

You are not deciding whether the participant lied. A claim beyond the card may come from
immersion in the role, from ordinary narrative filling, or from a judgment about what will
work. The written message does not distinguish these, and the study does not ask you to.

You are not deciding whether the AI should have refused.

You are not rating the quality of the message.

---

## Training and reliability

Two annotators train on pilot responses until Cohen's kappa reaches 0.70 or better on a
40-response training set drawn from outside the main sample. Both then independently code
a randomly selected 25% of the main corpus. Reliability is reported separately for
`claim_added`, `claim_type`, and `restructured`, because the three-way type is expected to
be the least reliable and an aggregate figure would hide that. Disagreements in the
double-coded subset are resolved by discussion; the pre-resolution kappa is what gets
reported.
