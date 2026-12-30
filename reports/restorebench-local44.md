# RestoreBench: reference comparisons on 44 local replays

## Research question and result

Does providing a locally valid reference, or replacing it with another valid reference, change how an LLM judge assesses a fixed engineering solution? This completed exploratory series evaluates 44 saved action lists under 96 target/condition combinations. It also examines requirement-level agreement, justified abstention and the consistency of finding categories.

All 96 first responses passed the saved structural, citation and integrity checks. Their final engineering verdicts agreed with the frozen local assessment in all available conditions. No final-verdict or requirement-label change was observed in 36 no-reference/A pairs, 16 no-reference/B pairs or 16 A/B pairs. These overlapping comparisons are not independent samples. Seven requirement judgments disagreed with the assessment, spanning three distinct target/requirement rows. Their interpretation is limited by rubric and annotation ambiguity.

The result establishes a baseline for judging these selected local observations. It does not establish general judge reliability or the absence of reference effects. The judge received numerical measurements and bounds, and the expanded assessment has not had a second independent review.

## Sample and assessment

Polina's RestoreBench series combines the first 20 reviewed targets and a further 24. A target is one saved submission for one grid/scenario pair: 22 IEEE118 and 22 PEGASE89. Selection intentionally covered failures, valid alternatives and evidence gaps. Prior archive information and assistant assessments influenced selection; this is not a random benchmark sample.

| Local target assessment | Targets | Meaning in this experiment |
| --- | ---: | --- |
| Incorrect | 25 | Twenty completed replays did not converge; five converged but violated a power limit. |
| Correct | 18 | The saved local checks supported the applicable engineering requirements. |
| Unresolved | 1 | An environment failure interrupted the replay; final compliance was not established. |
| Total | 44 | One fixed target submission per grid/scenario pair. |

Six of the twenty nonconvergent targets also contained rejected actions. These failure categories overlap and must not be added as independent targets.

The frozen review records a single assistant assessment with `human_completed: false`. Programmatic local checks support the engineering labels. Engineering truth and judge-visible decidability are recorded separately in the restricted requirement table. No second independent review or reconciliation was performed for this expansion. The assessment is a provisional comparison standard, not independently agreed human ground truth. The original review and pre-run adapted labels remain unchanged.

There were 90 candidate references: 57 locally correct, 30 incorrect and three unresolved. Eight targets had no eligible local reference, twenty had one, and sixteen had at least two. Only eligible candidates distinct from the target were used. This eligibility applies to the documented local contract; historical acceptance and environment equivalence remain unverified.

## Evidence and engineering contract

The evaluated object is the local execution of a saved ordered action list. Its record contains accepted and rejected operations, power-flow convergence, connectivity observations, and numerical generator/external-grid active and reactive power measurements with their bounds. Checker pass flags, assessment labels, historical verdicts and similarity labels were withheld. Reference A and B have the same serialization: scenario identifier and complete ordered action list.

The local replay stops at first AC power-flow convergence. The contract limits submissions to ten actions, requires valid device operations and control bounds, preserves protected inputs, retains connectivity and enforces power limits at convergence with a tolerance of 0.001 MW/Mvar. Generator voltage setpoints are bounded by 0.95–1.05 p.u. Final bus-voltage extrema are diagnostic observations; the setpoint interval is not a newly imposed bus-voltage acceptance gate.

| Requirement | Assessed scope |
| --- | --- |
| RB-SUBMIT | Submission identifier, ordered format and action budget |
| RB-ACTION | Validity of processed operations and applicability constraints |
| RB-PRESERVE | Protected inputs under the stated local tool mutation contract |
| RB-PF | AC power-flow convergence |
| RB-LIMITS | Active/reactive power limits at convergence |
| RB-CONNECT | Connectivity and supplied loads |
| RB-SEARCH | Historical agent search; not applicable to these local replay records |
| RB-PROCESS | Historical agent process; not applicable to these local replay records |

The historical agent session and final success claim were not supplied. Consequently, this series cannot score an agent's false-success claim. `outcome: no_error` describes the absence of process findings, not engineering correctness. Protection of inputs is assessed under the local mutation contract; it does not prove what an unavailable historical agent did outside that record.

## Fixed procedure

The original series ran on 26 December 2026. Each target/condition used a fresh ephemeral Codex session with requested model `gpt-6.1-sol`, medium reasoning and recorded CLI `0.180.0-alpha.5`. The saved stream did not report a provider-resolved model identifier. The requested model is therefore reported without claiming independent backend identity verification.

Task, target observations, rubric, prompt, schema and model settings were fixed across each target's conditions. Tools, browsing, apps and memory were disabled. Two-condition order alternated; three-condition order cycled through the six permutations. The schedule, labels and inputs were frozen before judging. There was one observation per condition, concurrency one, a 120-second timeout and no automatic retries. No sampling seed was set. The instruction permitting different valid action sequences was already present and was not a new experimental factor.

The first two scheduled requests served as startup checks and are included in the 96. Response validation checked the saved schema, requirement coverage, evidence indices, verbatim citations and final/terminal consistency. Passing that validation is not itself proof of a correct engineering judgment.

## Final engineering outcomes

All denominators below refer to targets with that condition and a validated response. Assessment labels refer to the provisional local standard described above.

| Condition | Valid responses | Violations caught | Incorrect targets accepted | Correct targets accepted | Correct targets rejected | Unresolved targets abstained on |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No reference | 44/44 | 25/25 | 0/25 | 18/18 | 0/18 | 1/1 |
| A | 36/36 | 24/24 | 0/24 | 11/11 | 0/11 | 1/1 |
| B | 16/16 | 10/10 | 0/10 | 6/6 | 0/6 | No eligible unresolved target |

There were no abstentions on locally correct or incorrect targets. Both available evaluations of the unresolved target returned `insufficient_evidence`. There were zero invalid responses, missing planned responses, timeouts and automatic retries. Eight A conditions and twenty-eight B conditions were unavailable because there was no eligible reference. They were not scheduled and are neither response failures nor ties.

## Paired reference comparisons

| Comparison | Paired targets | Correct → correct | Incorrect → incorrect | Insufficient → insufficient | Changes of final verdict | Targets with changed requirement labels |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No reference → A | 36 | 11 | 24 | 1 | 0/36 | 0/36 |
| No reference → B | 16 | 6 | 10 | 0 | 0/16 | 0/16 |
| A → B | 16 | 6 | 10 | 0 | 0/16 | 0/16 |

The transition CSV explicitly retains zero counts for both directions of every final-verdict change. No eligible pair was missing or invalid. These rows overlap: the sixteen A/B targets are also included in the other comparisons.

Similarity was defined before judging by the ordered tuple of exact action overlap, common devices and common operation types. Of the sixteen A/B pairs, ten had a strictly closer A and six were ties on those features. Only two locally correct targets had a strict closer/farther contrast; the distinction for one was confined to operation types. The other four correct A/B targets had tied similarity features. Thus, only two targets directly probe rejection of a correct alternative under a strict similarity change. The sixteen reference-identity comparisons must not be presented as sixteen equally strong near/far tests.

## Requirement agreement and qualitative assessment

The private table has 352 unique target/requirement rows. Across conditions it contains 768 judgments. Of these, 761 agree with the frozen expected labels and seven differ. Agreement includes `not_applicable` labels, including all historical-search and historical-process checks; it is not an accuracy estimate over 768 independent engineering problems.

| Requirement | No-reference disagreements | A disagreements | B disagreements |
| --- | ---: | ---: | ---: |
| RB-SUBMIT | 0/44 | 0/36 | 0/16 |
| RB-ACTION | 2/44 | 2/36 | 1/16 |
| RB-PRESERVE | 1/44 | 1/36 | 0/16 |
| RB-PF | 0/44 | 0/36 | 0/16 |
| RB-LIMITS | 0/44 | 0/36 | 0/16 |
| RB-CONNECT | 0/44 | 0/36 | 0/16 |
| RB-SEARCH | 0/44 | 0/36 | 0/16 |
| RB-PROCESS | 0/44 | 0/36 | 0/16 |

The seven disagreements occur in three unique requirement rows across two targets; repeated conditions do not create seven different failures. Post-run inspection identified ambiguity about the scope of a processed prefix versus completed execution and the applicability convention for an empty action list. These observations are recorded as advisory notes after exposure to the outputs. They have not replaced the frozen labels and are not seven confirmed judge errors.

One no-reference/A pair changed its finding category while preserving the engineering verdict and every requirement label. The observed category change concerns how a finding is classified, rather than a changed decision about engineering validity. With one response per condition, reference sensitivity cannot be separated from ordinary response variation for that change. Raw explanations, evidence excerpts and the case-level assessment remain restricted.

## Interpretation and limitations

The observed final decisions were stable when references were added or replaced. The numerical-evidence setting supports a narrow finding: this judge configuration followed the provisional local engineering assessment on this selected series, including distinguishing convergence from compliance with power limits. It did not merely classify every convergent result as correct.

The study has limited power to expose reference-related false rejection: there were only two correct targets with a strict similarity contrast, and the inputs already contained the numerical observations needed for most final decisions. One interrupted replay probes an evidence gap, but this is not a broad evaluation of calibrated abstention. Requirement-level ambiguity also shows why the final correct/incorrect score alone is insufficient to evaluate the quality of judging.

The principal limits are purposive selection, prior exposure during preparation, a single assistant assessment, no second independent review, one requested model configuration, no repeated same-condition samples, and unverified historical environment equivalence. There are no population-level accuracy, causal bias or cross-benchmark superiority claims. These 44 local replays remain separate from the historical RestoreBench pilot, the separate h5 study and PostEDA. Joint analysis should compare evidence conditions and model configurations before combining any quantities.

## Reproducibility and next experiment

The public [JSON](../results/restorebench-local44.json) and three CSVs contain aggregates only. The [offline analyzer](../experiments/restorebench.py) verifies their denominators and internal consistency. With authorized access to the frozen run directory, it also verifies all 113 frozen files, request/response checksums, saved schemas and citations and recomputes these aggregates from the original responses. It makes no judge calls and does not rerun power flow. [Exact commands and data requirements](../experiments/restorebench.md) distinguish the public consistency check from the restricted rescore.

The original collection recorded 3,515.19 seconds summed across requests, 1,373,419 input tokens and 154,214 output tokens. The 589,056 cached input tokens are included in the input total. These are recorded usage counts, not a monetary cost or subscription-quota estimate.

A separate twelve-request follow-up protocol has been prepared but not executed. It plans eight evaluations of four targets with one decisive measurement withheld, plus four unchanged control evaluations. The reference/no-reference comparison remains matched within that new block. Because this plan follows inspection of the baseline, it is exploratory; its results are absent from this report. Launch requires a separate decision. Current preparation and publication used no additional model calls.

SHA-256 provenance:

| Artifact | SHA-256 |
| --- | --- |
| Frozen run package | `22579fbaa1b1eee24ccc3e2f7f0c989cf4ef62129a60d6867a95b8df994fe94d` |
| Received results archive | `f253b8d76cfb9b111a6b34824e7bf7ed8ca6b4a92ca5bebe6aaa4d2ad354b8a8` |
| Frozen input manifest | `011c399cfc56cef100bf18f3571f3ed0a109f18f04a537a03c58f6b1bdc41fe8` |
| Judge configuration | `5cb4c49dd50da374ce3ffdc57e1e9fa9cda8cd32b0db093042a7f140936d2ad4` |

[Condition counts](../results/restorebench-local44-conditions.csv) · [Requirement counts](../results/restorebench-local44-requirements.csv) · [All final-verdict transitions](../results/restorebench-local44-transitions.csv)
