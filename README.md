# Reference Sensitivity of LLM Judges for Engineering Agents

This research project asks whether an LLM judge changes its verdict on a fixed engineering submission when it sees a different valid reference solution. Ivan ([@iverosh](https://github.com/iverosh)) and Polina ([@polinafominykh](https://github.com/polinafominykh)) began this work in the private Industrial Agent Bench (IAB) repository. This repository brings together the public research materials for IAB Issue #96.

## Experiment

A judge evaluates the same target under three conditions: no reference (N), reference A, and reference B. The review assesses engineering validity separately from similarity to the target. For PostEDA, the rubric examines design-rule violations and layout preservation. For RestoreBench, preparation focuses on action validity, AC convergence, and operating limits.

## Results

In the completed PostEDA experiment, all six judge sessions returned valid responses. The overall engineering verdict stayed the same across the primary reference swap. A second swap also left the verdict unchanged, with differences in the reference's source conditions that limit the comparison. Each condition was sampled once per target. These observations describe the pilot cases.

The [experiment report](reports/posteda-reference-swap.md) gives the denominators and explains why the second swap is supplementary. [Research status](STATUS.md) records the contributions from IAB and the state of the RestoreBench work.

## Run and verify

- [Experiment code and input requirements](experiments/README.md)
- [Aggregate PostEDA results](results/posteda-summary.json)
- [Research status and merged updates](STATUS.md)

The original traces, judge responses, and reviewer annotations are access-restricted. The experiment code can replay the archived protocol with the original snapshot and the documented CLI version.
