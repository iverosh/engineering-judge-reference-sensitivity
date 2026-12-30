# Research Status

## Current status

The PostEDA DRC pilot and subsequent analyses are listed below. A separate [RestoreBench local replay series](reports/restorebench-local44.md) reports 44 targets and 96 validated responses. Historical RestoreBench reference eligibility remains unverified; the local series does not replace that pilot. See the [PostEDA report](reports/posteda-reference-swap.md) for the pilot results and limitations.

## Research carried over from IAB

These entries describe work originally performed in the private Industrial Agent Bench repository. Work package and issue numbers refer to that repository.

| Period | Contribution | Research outcome |
| --- | --- | --- |
| October 2026 | **Ivan — PostEDA and FoamBench scouting (WP10, WP12).** Read benchmark papers and artifacts, ran candidate tasks, and audited automated checks. | Identified where the checks could accept a stock tutorial or overlook broad edits. This informed the decision to verify each engineering requirement independently. |
| October 2026 | **Polina — RestoreBench and StructureClaw scouting (WP09, WP11).** Examined benchmark tasks and reference implementations. Tested restoration with and without the ranking helper and validated selected structural design cases. | Identified restoration tasks with passing reference solutions and failing no-op controls. Documented tasks where the helper made a material difference to evaluation. |
| October–November 2026 | **Ivan — PostEDA checkpoints and edit scope (WP13, WP15).** Documented the rationale for layout checks and tested reference repairs and controls. Investigated a locality check for tasks with scoped edits. | Established how to assess DRC and layout preservation separately. The locality investigation informed the pilot's rule to apply a scope constraint only where the task requires it. |
| October–November 2026 | **Polina — Engineering checkpoints and coupled constraints (WP14, Issue #72).** Defined RestoreBench and StructureClaw checks and evaluated combinations of constraints on structural tasks. | The RestoreBench checks covered valid actions, AC convergence, and the action budget. These checks informed the requirement-by-requirement rubric. |
| November–December 2026 | **Ivan — Paired judge pilot (Issue #74).** Compared trace-only and reference-assisted judging on 20 PostEDA and Modelica traces. | Both conditions reached a trace-level F1 of 0.800 on the selected set. The pilot provided the paired design that #96 extended to compare two references. |
| December 2026 | **Polina — RestoreBench review preparation (Issues #74 and #95).** Prepared engineering verification and a guide for independent review of two targets and a candidate reference from the same restoration task. | Defined evidence requirements for valid actions, convergence, and operating limits, and documented which evidence the judge could see. |
| December 2026 | **Ivan — PostEDA reference swap (Issue #96).** Reconciled the engineering review, ran the three judge conditions for each of two targets, and verified the comparison. | No overall verdict changed in the primary swap. The supplementary swap also showed no change. See the [experiment report](reports/posteda-reference-swap.md). |

## Project updates

Future research PRs include a report in `reports/` and a dated entry in this section. The entry becomes part of the project record when the PR merges into `main`.

- 2026-12-30 · Ivan · [Reference changes and repeatability](reports/posteda-repeatability.md) (S2–S4). Direct flips occurred in 2.89% of same-reference pairs and 2.99% of cross-reference pairs. [Aggregate counts](results/posteda-repeatability.json).

- 2026-12-30 · Ivan · [Final messages and diagnostic evidence](reports/posteda-finals.md) (S5–S7). Of 74 S7 judgments of violating layouts, 58 correctly rejected the file and 36 met the provisional evidence standard. [Aggregate counts](results/posteda-finals.json).

- 2026-12-30 · Ivan · [Controlled area violations](reports/posteda-geometry.md) (P01, P05, P13). The judge accepted the file in 39/114 evaluations of violations, including nine with a correct area FAIL. [Aggregate counts](results/posteda-geometry.json).

- 2026-12-30 · Ivan · [Presentation and JSON field order](reports/posteda-format.md) (P02, P03, P14). Area violations were missed in 14/30 judgments with verdict first and 0/30 with reason first. [Aggregate counts](results/posteda-format.json).

- 2026-12-30 · Ivan · [Measurement transfer and programmatic checks](reports/posteda-transfer.md) (P04 and S7 replay). On matched traces, raw and formula inputs both yielded 26/28 correct verdicts. Offline substitution gave 147/148 on S7. [Aggregate counts](results/posteda-transfer.json).

- 2026-12-30 · Polina · [RestoreBench reference comparisons on 44 local replays](reports/restorebench-local44.md). All 96 final verdicts agreed with the provisional local assessment. No final-verdict or requirement-label changes occurred across 36 no-reference/A, 16 no-reference/B and 16 A/B pairs. Seven requirement judgments differed from frozen labels, with scope/applicability ambiguities retained separately. [Aggregates](results/restorebench-local44.json) and [offline verification](experiments/restorebench.md). The twelve-request follow-up is prepared but not run.
