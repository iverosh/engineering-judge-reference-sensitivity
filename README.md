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

The five rows account for 1,625 attempts. Another ten attempts in the interrupted P06 series are recorded in the [transfer report](reports/posteda-transfer.md). Including the six original pilot sessions gives **1,641 attempts** across all studies. Of these, 1,613 responses passed validation, 17 prompts were rejected, six responses cited invalid event indices and five requests hit quota. Counts include technical retries and diagnostic cases. Synthetic smoke checks are excluded.

The figures above are an inventory. They include 120 archived P05 sessions and ten P06 attempts outside the analytical scope. No pooled accuracy or cross-model comparison is reported. The S7 replay reuses existing judgments.

## Run and verify

Run `python -B experiments/verify_all.py` from the repository root to check all five public summaries and reconcile the attempt counts without model calls. The [verification guide](experiments/README.md) lists the optional restricted inputs for independent rescoring.

- [Experiment code and input requirements](experiments/README.md)
- [Aggregate PostEDA results](results/posteda-summary.json)
- [Research status and merged updates](STATUS.md)

The original traces, judge responses, and reviewer annotations are access-restricted. The pilot code can replay the archived protocol with the original snapshot and the documented CLI version.
