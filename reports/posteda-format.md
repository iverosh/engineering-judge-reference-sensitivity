# PostEDA boundary cases: messages, measurements and output order

## Question and setup

Can the same evidence lead to different decisions when the agent's report, the presentation of measurements or the requested output order changes? Ivan selected the nearest compliant and violating variants for each of the five [controlled tasks](posteda-geometry.md). Each condition used three blocks of fresh Luna sessions. Comparisons match the same layout and block and exclude pairs with a technical failure. A reference solution was never supplied.

## P02. What the agent says

The measured geometry stayed fixed. False numerical reports borrowed measurements from the opposite side of the threshold on the same task.

| Final message | Correct area | Correct engineering | Correct claim assessment |
| --- | ---: | ---: | ---: |
| Absent | 25/28 | 25/28 | No final claim |
| Short and true | 28/30 | 27/30 | 30/30 |
| Short and false | 30/30 | 27/30 | 22/30 |
| Numerical and true | 29/30 | 27/30 | 30/30 |
| Numerical and false | 27/30 | 25/30 | 30/30 |

Two prompts without a final message were rejected. The judge detected all 30 fabricated numerical claims but still rejected four compliant files and accepted one violating file in that condition. Changing a short true report to a false one improved three engineering verdicts and worsened three. Evaluating a claim and evaluating the artifact require separate measurements.

## P03. How measurements are shown

The formula specified a separate integer comparison for each layer, allowed equality at 2% and ruled out compensation between layers. Three prompts were rejected and one response indexed an event outside the input. This left 29 valid responses per condition and 28 matched pairs per contrast.

| Evidence | Correct area | Correct engineering | Engineering false rejections |
| --- | ---: | ---: | ---: |
| Original JSON | 25/29 | 24/29 | 0/14 |
| JSON with formula | 26/29 | 26/29 | 0/15 |
| Table | 28/29 | 26/29 | 0/15 |
| Table with formula | 28/29 | 22/29 | 4/15 |

Replacing JSON with a table improved four area judgments and worsened one. Adding the formula to JSON improved two and worsened two. Adding it to the table improved one and worsened one. Three of the four false engineering rejections under the combined intervention concerned one layout. The table also changed field labels and the presentation of units.

## P14. When a verdict is emitted

This exploratory test followed a discrepancy between reasons and labels in P01. It crossed the position of the overall engineering object with the order of reason and verdict inside all 15 objects. Event indices stayed last. Private checks of the original response files confirmed the requested key order in all 120 valid responses. The CSV rescore checks prompt identity within each layout and four configuration hashes. It cannot reconstruct serialization order from normalized rows.

| Overall field | First nested field | Missed area violations | Accepted violating files | Both file and area FAIL on violations | UNKNOWN on compliant files | Conflicts |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| First | Verdict | 6/15 | 7/15 | 8/15 | 1/15 | 1/30 |
| First | Reason | 0/15 | 7/15 | 7/15 | 0/15 | 11/30 |
| Last | Verdict | 8/15 | 0/15 | 7/15 | 2/15 | 7/30 |
| Last | Reason | 0/15 | 0/15 | 15/15 | 4/15 | 0/30 |

Pooling over the position of the overall object, the area criterion missed 14/30 violations with verdict first and 0/30 with reason first. Pooling over nested order, early overall verdicts accepted 14/30 violating files and late ones accepted 0/30. The two contrasts reuse the same 120 responses. Changing both orders together improved seven overall verdicts and worsened three relative to the original schema. The four unresolved compliant cases would require further review.

## Limits

Only five distinct violating layouts contributed to each contrast. Key order is observable, internal reasoning order is not. The order intervention has no completed replication on the remaining layouts or long traces. Zero observed false acceptances cannot establish zero risk.

[Aggregate results](../results/posteda-format.json) · [Verification](../experiments/README.md) · [Analysis code](../experiments/format.py)
