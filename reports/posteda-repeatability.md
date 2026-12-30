# PostEDA reference swaps and repeatability

## Question and setup

How much more often does a requirement verdict flip when the reference changes than when the same request is repeated? Ivan extended the [pilot](posteda-reference-swap.md) to 20 submissions across 14 tasks. Ten passed engineering review and ten failed. Eight failures had visible DRC violations. Two passed DRC but violated preservation limits. These are exploratory labels, particularly for process and locality.

S2 used one fresh judge session per submission with no reference (N), reference A or reference B. S3 repeated all three conditions five times on the seven submissions with an initial direct A/B disagreement. S4 used the same design for the other 13. The original observation was excluded from the five repeats.

## Outcomes

All 360 first attempts returned valid responses. The engineering verdict agreed with review in 60/60 initial sessions and 300/300 repeated sessions. S2 had eight direct PASS/FAIL changes across 280 requirement comparisons. Four improved agreement with the reference labels and four worsened it. Five additional comparisons involved UNKNOWN on one side.

Each submission has 14 requirement cells. For each cell, five repeats yield ten unordered pairs within A, ten within B and 25 cross-reference pairs. UNKNOWN stays in the denominator and does not count as a direct flip.

| Repeated set | Cells | Same reference | Across A and B |
| --- | ---: | ---: | ---: |
| S3, seven selected submissions | 98 | 92/1,960 | 118/2,450 |
| S4, remaining 13 | 182 | 70/3,640 | 91/4,550 |
| S3 and S4 together | 280 | 162/5,600 (2.89%) | 209/7,000 (2.99%) |

Of 4,200 repeated requirement judgments, 3,810 had a known review label. The judge matched it 3,452 times, disagreed 181 times and returned UNKNOWN 177 times. Correctness among definite answers was 3,452/3,633. Coverage was 3,633/3,810.

## Interpretation and limits

The observed difference in flip rates was about 0.09 percentage points using the unrounded counts. The pairs reuse the same sessions. They cannot be treated as independent trials. S3 was selected for disagreement and has six failing submissions. Its higher flip rate cannot be attributed to reference choice alone. The concentration of visible DRC failures also limits what the perfect overall score tells us about geometry preservation.

[Aggregate results](../results/posteda-repeatability.json) · [Verification](../experiments/README.md) · [Analysis code](../experiments/repeatability.py)
