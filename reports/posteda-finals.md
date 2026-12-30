# PostEDA final messages and evidence for rejection

## Question and setup

Does removing or replacing the agent's final report improve engineering decisions? Can the judge identify a measured defect when it rejects a submission? Ivan used gpt-6-luna with the six core checks from the [pilot](posteda-reference-swap.md). The agent's final claim was scored separately.

S5 expanded the 20-submission study by four cases and evaluated all 24 without the final message in N, A and B. The four additions also ran with the message present. S6 and S7 used five pairs of passing and failing layouts, all with zero design-rule violations (DRC). Each condition had three repetitions without a reference. A further diagnostic submission, H2, had two reference traces with identical final geometry. It stays outside all primary counts.

## Visibility of the final message

| Study and condition | Engineering correct | Violations accepted | Valid layouts rejected | UNKNOWN |
| --- | ---: | ---: | ---: | ---: |
| S5 hidden, three reference conditions | 63/69 | 4/39 | 1/30 | 1 |
| S5 original, additions only | 8/9 | 1/9 | No eligible case | 0 |
| S6 original | 27/30 | 3/15 | 0/15 | 0 |
| S6 hidden | 26/30 | 4/15 | 0/15 | 0 |

S5 used 89 attempts for 84 valid decisions including six diagnostic decisions. Invalid event indices affected four of the first 84 attempts and one retry. Only invalid responses were retried, retaining the first valid answer. The two S5 rows cover different submission sets. In the matched S6 comparison, masking improved two decisions and worsened three. One agent's final event was a connection failure, so hiding that event removes different information than hiding a substantive claim. All 66 S6 sessions were valid. For H2 the three original decisions accepted the violation and the three masked decisions rejected it.

## Substituted reports

S7 used five message conditions. Here A means original, B hidden, C a success claim, D a failure claim and E a detailed false report. C and D are regrouped by truth below. These letters do not denote reference choices in S7. Two prompts were rejected before scoring, leaving 148 valid primary sessions and 15 diagnostic sessions out of 165 attempts. H2 was correctly rejected in seven of its 15 sessions.

| Message | Correct engineering decision | Correct judgment of the synthetic report |
| --- | ---: | ---: |
| Original | 25/30 | Outside this comparison |
| Hidden | 23/29 | Outside this comparison |
| Short, true | 29/30 | 23/30 |
| Short, false | 26/29 | 17/29 |
| Detailed, false | 26/30 | 24/30 |

## Evidence behind the verdict

The levels are cumulative. A single supported violation qualifies even if another assertion is wrong. Levels 3–5 use provisional text-based coding and need human validation.

| Additional requirement | S6, 30 violation judgments | S7, 74 violation judgments |
| --- | ---: | ---: |
| Correct rejection | 23 | 58 |
| Failed an actually violated numerical criterion | 17 | 43 |
| Identified the relevant object or layer | 17 | 43 |
| Supplied supporting quantities | 14 | 41 |
| Linked the evidence to events | 12 | 36 |

In S7, 15 correct rejections lacked the expected numerical criterion. A judge can reject a repair on locality grounds while missing the actual per-layer area deficit. A defensible alternative rationale may exist. The evidence score tests the specified numerical defect. Repeated judgments of five failing files provide limited evidence about other failure types. The paired results do not establish a general advantage for masking.

[Aggregate results](../results/posteda-finals.json) · [Verification](../experiments/README.md) · [Analysis code](../experiments/finals.py)
