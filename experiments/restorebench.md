# RestoreBench local44: offline verification

This is the completed 44-target, 96-response local replay series. The code below analyzes saved responses. It never invokes a model, Codex, an API or a power-flow solver. Python 3.10 or later and its standard library are sufficient.

## Public check

From the repository root:

```sh
python3 -B experiments/restorebench.py
```

This verifies the published target and response counts, condition denominators, verdict transitions, requirement accounting and exact agreement between the JSON and its CSV exports. It checks consistency of the public record. Without the private inputs it cannot establish that the saved engineering evidence or labels were correct.

## Recompute from restricted inputs

Place the authorized frozen `RestoreBench-44-run` package and its received `results/` directory outside the public checkout. Keep the original files unchanged. Then run:

```sh
python3 -B experiments/restorebench.py --data /path/to/authorized/RestoreBench-44-run
```

The directory must contain the frozen `manifest.json`, `config.json`, `schedule.json`, `response-schema.json`, `private/labels.json`, `private/cases.json`, `private/reference-eligibility.csv`, all request files and the remaining frozen package files. Its `results/` must contain `runtime.json` and the saved per-request `attempt.json` and `response.json` files.

The analyzer checks the pinned manifest and configuration, every frozen file, the request and response hashes, saved schema and verbatim target-evidence citations, and complete requirement coverage. It computes the aggregate counts directly from the saved responses and frozen labels, then requires exact equality with the public JSON and CSVs. The validation functions are adapted from the frozen package's validator; the schema itself is read from the verified package. No private Python file is executed. Failed integrity or consistency checks stop the command rather than silently changing the report.

For an intentional regeneration of the four aggregate files after verifying the same inputs:

```sh
python3 -B experiments/restorebench.py --data /path/to/authorized/RestoreBench-44-run --write
```

This writes only `results/restorebench-local44.json` and the three corresponding aggregate CSVs. It does not modify the restricted inputs, individual labels or saved answers. Per-target identities, reference identities, measurements, excerpts, explanations and annotations are never exported by this analyzer.

The existing private analysis archive contains a broader audit of recorded session streams and the original table-generation path. Public verification does not recreate the historical environment or independently rerun the engineering checks. Hashes of the frozen package, received results and configuration are recorded in the [report](../reports/restorebench-local44.md).

## Interpreting the outputs

- `restorebench-local44.json` contains aggregate sample composition, review provenance, runtime metadata, outcomes, transition matrices, similarity strata, requirement-label agreement and recorded usage.
- `restorebench-local44-conditions.csv` contains one row per condition and separate local-correct, local-incorrect and unresolved denominators.
- `restorebench-local44-requirements.csv` contains one row per condition and requirement. Disagreement is with a provisional frozen assessment, not automatically a confirmed judge error.
- `restorebench-local44-transitions.csv` contains all nine final-verdict transitions per comparison, including zeros. The three comparisons overlap and must not be added as independent samples.

Unavailable reference conditions are separate from missing or invalid scheduled responses. `no_error` is a process-finding outcome, not a correct engineering verdict. The expanded labels are a single assistant assessment with no second independent review. Case-level material stays in the agreed restricted channel.
