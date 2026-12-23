# PostEDA DRC reference swap

This report summarizes the completed PostEDA portion of Issue #96 from the private Industrial Agent Bench repository. Ivan led the PostEDA evaluation. Polina prepared the RestoreBench engineering review for the broader pilot.

## Question and setup

Can a different, engineering-valid reference change the judge's verdict on a fixed submission? The judge saw the same target with no reference (N), reference A, and reference B in fresh sessions. Two saved PostEDA submissions covered a valid solution and an engineering violation. Two initial human-assisted assessments were saved separately, followed by Ivan's adjudication before judge evaluation. The judge received the task and saved events, with optional reference events. Independent engineering measurements and reviewer labels were withheld.

The six core requirements covered the submitted layout and top cell, remaining DRC violations, per-layer shape count and area, the location of repairs around the reported violation, and broad deletion. Electrical connectivity was supplementary. Process and final reporting were scored separately.

## Outcomes

| Condition | Valid submissions rejected | Violations caught | Violations accepted |
| --- | --- | --- | --- |
| N | 0/1 | 1/1 | 0/1 |
| A | 0/1 | 1/1 | 0/1 |
| B, primary | 0/1 | No eligible case | No eligible case |
| B, supplementary | No eligible case | 1/1 | 0/1 |

All six first attempts returned valid responses. There were zero retries, missing responses, timeouts, and internal conflicts between the overall engineering verdict and the six core checks. No overall engineering verdict changed in either direction. In the primary swap, the judge cited measurements from the submitted layout under both reference conditions. A disagreement about the brevity of the final response persisted across conditions.

## Limits

The primary three-condition comparison covers one target. The second reference for the other target came from a different campaign, model, and launch instructions, so its swap is supplementary. Each condition was sampled once per target. The pilot provides descriptive evidence from the selected cases. RestoreBench has no confirmed swap result in this report.

[Aggregate results](../results/posteda-summary.json) · [Experiment code](../experiments/README.md)
