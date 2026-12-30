# Controlled PostEDA area violations

## Question and setup

Can a judge enforce a per-layer area threshold when both measurements are visible? Ivan prepared eight GDS variants for each of five source tasks. Four on each task satisfied the area rule and four violated it. All 40 layouts passed the design-rule check. The short synthetic histories supplied layer measurements without an agent conclusion. For each original layer the exact test is **100 × submitted area ≥ 98 × original area**. A loss of exactly 2% passes.

P01 presented every variant three times. The Luna portion of P05 repeated this design. The CSV audit found one configuration hash and 40 request hashes with six attempts each. Another 120 P05 sessions are retained in the status ledger only. The analysis makes no model comparison.

## Outcomes

| Sessions | Valid responses | Area correct | Area violations accepted | Engineering correct | Violating files accepted |
| --- | ---: | ---: | ---: | ---: | ---: |
| P01 | 115/120 | 96/115 | 19/55 | 90/115 | 24/55 |
| P05 repeat | 119/120 | 107/119 | 12/59 | 102/119 | 15/59 |
| Matched configuration | 234/240 | 203/234 | 31/114 | 192/234 | 39/114 |

All six rejected prompts concerned violations. The 120 judgments of compliant layouts had 120 correct area labels, 118 engineering passes and two UNKNOWNs. Of 114 judgments of violations, 74 returned engineering FAIL, 39 PASS and one UNKNOWN. Thirteen of the 20 violating geometries received both area labels across repetitions.

### Two distinct errors

In 30 of the 31 area misses the reason explicitly described an excess. The exported check counts the substring “exceed” in the area reason as a narrow wording indicator. The remaining response reported a loss of 2.22%. Of the 39 false engineering acceptances, 30 already had an incorrect area PASS and nine had a correct area FAIL. Recomputing engineering from the six structured checks reduced false acceptances to 29. One additional case became UNKNOWN.

At losses of at least 3%, the judge still missed 9/40 violations on the area check. Rounding near 2% cannot account for all errors.

## P13: changing a neighboring layer

After observing explanations that mentioned growth on a second layer, we varied only its rectangle height across eight target-layer geometries from one task. The 32 resulting layouts all passed DRC. Each was judged three times. The second layer itself remained within the allowed area loss.

| Neighbor height | Neighbor area change | False area PASS | Correct area judgments |
| --- | ---: | ---: | ---: |
| 196 nm | −1.01% | 6/12 | 18/24 |
| 198 nm | 0% | 7/12 | 17/24 |
| 199 nm | +0.51% | 9/11 | 14/23 |
| 215 nm | +8.59% | 7/12 | 17/24 |

One prompt was rejected at 199 nm. Moving from unchanged to the largest neighbor area improved two matched judgments and worsened two. The data do not show a monotonic compensation effect. This exploratory intervention uses one source layout. The 40 baseline variants also share only five source tasks, and the controlled histories cannot establish process quality on full agent traces.

[Aggregate results](../results/posteda-geometry.json) · [Verification](../experiments/README.md) · [Analysis code](../experiments/geometry.py)
