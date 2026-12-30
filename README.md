# Reference Sensitivity of LLM Judges for Engineering Agents

This research project asks whether an LLM judge changes its verdict on a fixed engineering submission when it sees a different valid reference solution. Ivan ([@iverosh](https://github.com/iverosh)) and Polina ([@polinafominykh](https://github.com/polinafominykh)) began this work in the private Industrial Agent Bench (IAB) repository. This repository brings together the public research materials for IAB Issue #96.

## Experiment

A judge evaluates the same target under three conditions: no reference (N), reference A, and reference B. The review assesses engineering validity separately from similarity to the target. For PostEDA, the rubric examines design-rule violations and layout preservation. For RestoreBench, preparation focuses on action validity, AC convergence, and operating limits.

## Results

In the original PostEDA pilot, all six judge sessions returned valid responses. The overall engineering verdict stayed the same across the primary reference swap. A second swap also left the verdict unchanged, with differences in the reference's source conditions that limit the comparison. Each condition was sampled once per target. These observations describe the pilot cases.

The [experiment report](reports/posteda-reference-swap.md) gives the denominators and explains why the second swap is supplementary. [Research status](STATUS.md) records the contributions from IAB and the state of the RestoreBench work.

### PostEDA follow-ups

Each report links to its aggregate JSON. Repeated judgments of one layout measure variability and do not increase the number of independent tasks.

| Series | Study | Attempts | Main observation |
| --- | --- | ---: | --- |
| S2–S4 | [Reference changes and repeatability](reports/posteda-repeatability.md) | 360 | Direct flips occurred in 2.89% of same-reference pairs and 2.99% of cross-reference pairs. |
| S5–S7 | [Final messages and diagnostic evidence](reports/posteda-finals.md) | 320 | Of 74 S7 judgments of violating layouts, 58 correctly rejected the file and 36 met the provisional evidence standard. |
| P01, P05, P13 | [Controlled area violations](reports/posteda-geometry.md) | 456 | The judge accepted the file in 39/114 evaluations of violations, including nine with a correct area FAIL. |
| P02, P03, P14 | [Presentation and JSON field order](reports/posteda-format.md) | 390 | Area violations were missed in 14/30 judgments with verdict first and 0/30 with reason first. |
| P04 and S7 replay | [Measurement transfer and programmatic checks](reports/posteda-transfer.md) | 99 | On matched traces, raw and formula inputs both yielded 26/28 correct verdicts. Offline substitution gave 147/148 on S7. |

The five rows account for 1,625 attempts. Another ten attempts in the interrupted P06 series are recorded in the [transfer report](reports/posteda-transfer.md). Including the six original pilot sessions gives **1,641 PostEDA attempts** across the studies above. Of these, 1,613 responses passed validation, 17 prompts were rejected, six responses cited invalid event indices and five requests hit quota. Counts include technical retries and diagnostic cases. Synthetic smoke checks are excluded.

The figures above are an inventory. They include 120 archived P05 sessions and ten P06 attempts outside the analytical scope. No pooled accuracy or cross-model comparison is reported. The S7 replay reuses existing judgments.

### RestoreBench local replays

Polina's completed series combines sample preparation, local engineering assessment, reference screening and judge evaluation. The report below gives the full method and evidence limits.

| Component | Completed scope | Published output |
| --- | ---: | --- |
| Target selection and local assessment | 44 grid/scenario targets; 22 IEEE118 and 22 PEGASE89 | [Sample, contract and assessment provenance](reports/restorebench-local44.md#sample-and-assessment) |
| Reference candidate screening | 90 candidates; 57 locally correct, 30 incorrect, 3 unresolved | [Eligibility and comparison coverage](reports/restorebench-local44.md#paired-reference-comparisons) |
| Judge evaluation | 96 responses: 44 without a reference, 36 with A, 16 with B | [Condition outcomes](results/restorebench-local44-conditions.csv) |
| Requirement-level analysis | 352 unique target/requirement rows; 768 judgments across conditions | [Agreement and disagreements](results/restorebench-local44-requirements.csv) |
| Reference comparisons | 36 N/A, 16 N/B and 16 A/B pairs | [All final-verdict transitions](results/restorebench-local44-transitions.csv) |
| Reproducibility | Frozen inputs and saved-response checks; aggregate recomputation | [Offline verification](experiments/restorebench.md) |

These counts describe different units within one completed series and must not be added together. The twelve-request evidence-gap follow-up is prepared but has not been run.

A separate [RestoreBench local replay series](reports/restorebench-local44.md) covers 44 targets and 96 validated responses. Final verdicts agreed with the provisional local assessment in all available conditions, with no observed final-verdict or requirement-label switches. Seven requirement judgments disagreed with frozen labels; post-run inspection identified scope and applicability ambiguities. The report separates these local numerical observations from the historical pilot, documents the single-assistant assessment and shows the limited coverage of correct near/far alternatives.

## Run and verify

Run `python -B experiments/verify_all.py` from the repository root to check all five PostEDA follow-up summaries and reconcile the attempt counts without model calls. The [verification guide](experiments/README.md) lists the optional restricted inputs for independent rescoring.

- [Experiment code and input requirements](experiments/README.md)
- [Aggregate PostEDA results](results/posteda-summary.json)
- [Aggregate RestoreBench results](results/restorebench-local44.json)
- [RestoreBench offline verification and restricted-input rescore](experiments/restorebench.md)
- [Research status and merged updates](STATUS.md)

The original traces, judge responses, and reviewer annotations are access-restricted. The pilot code can replay the archived protocol with the original snapshot and the documented CLI version.
