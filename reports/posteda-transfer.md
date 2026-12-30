# PostEDA transfer to archived traces

## Question and setup

Does showing the judge measurements from the submitted file improve its decisions on real agent histories? How much would change if software supplied the numerical criterion verdicts directly?

Ivan used the ten main submissions and the separate H2 diagnostic from the [final-message study](posteda-finals.md). Each P04 condition had three repetitions with no reference and the final report masked. The raw prompts match the hidden condition of S7 by target and request hash. The numbers condition appended before-and-after counts and areas measured on the submitted GDS, after expanding placements. The formula condition also specified the area and count limits. No computed verdict was appended.

## P04 outcomes

| Input | Correct overall | Violations accepted | Valid files rejected | Correct failed criterion | Criterion and rejection |
| --- | ---: | ---: | ---: | ---: | ---: |
| Raw history | 28/30 | 2/15 | 0/15 | 10/15 | 10/15 |
| With measurements | 26/29 | 2/14 | 1/15 | 10/14 | 10/14 |
| Measurements and formula | 26/28 | 0/13 | 1/15 | 12/13 | 11/13 |

The last two columns count at least one actual numerical violation marked FAIL. They do not require a fully supported explanation. Three rejected prompts came from the same violating submission. There was one engineering UNKNOWN in the formula condition.

On the 28 matched raw and formula pairs, both conditions had 26 correct outcomes. One decision improved and one worsened. Detection of the violated criterion rose from 10/13 to 12/13 on these same pairs. Raw to measurements alone yielded two improvements and three losses across 29 complete pairs. These changes are small against baseline variation. Identical raw prompts in S7 yielded 23/29 correct primary decisions.

H2 was correctly rejected in two of three raw sessions and all six sessions with measurements. With measurements alone, none of three marked the actual shape-count violation. All three did with the formula. This illustrates how the final verdict can hide a missed defect.

## Offline intervention on S7

This separate calculation reused all 148 valid primary S7 responses. The six-check rule combines the judge's structured decisions. Subsequent rows replace one or both numerical checks with results computed from independently measured submitted files. The other four criteria remain the judge's decisions.

| Decision source | Correct | False accept | False reject | UNKNOWN |
| --- | ---: | ---: | ---: | ---: |
| Direct engineering verdict | 129 | 15 | 3 | 1 |
| Combine the six model checks | 129 | 14 | 2 | 3 |
| Replace area, then combine | 135 | 10 | 0 | 3 |
| Replace count, then combine | 143 | 2 | 2 | 1 |
| Replace both, then combine | 147 | 0 | 0 | 1 |

Shape losses can exceed their allowance even when per-layer area loss stays well below 2%. That is why an area check alone cannot cover all five selected defects. The remaining unresolved case concerns evidence that the file could be read and was nonempty.

## Limits and accounting

The numerical measurements also informed the reference labels. The 147/148 result describes a retrospective intervention with privileged information on selected violations. It cannot estimate judge-only accuracy or performance on an unseen defect class. The export rescore checks the saved replacement decisions against the original responses and recomputes these totals. It does not reconstruct the GDS measurements.

The last archival series, P06, stopped after ten of 150 planned attempts. Five responses were valid and five requests hit quota. They are counted only in the status ledger. P07–P12 and P15–P16 had no attempts. These are separate from the 99 P04 attempts. Replaying S7 added no calls.

[Aggregate results](../results/posteda-transfer.json) · [Verification](../experiments/README.md) · [Analysis code](../experiments/transfer.py)
