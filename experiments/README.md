# PostEDA experiment code

## Original two-target pilot

`run.py` is the judge runner from the private IAB experiment. It builds the requests, launches a fresh Codex session per condition, checks response schemas and event indices, and records attempt metadata. `score.py` verifies the frozen inputs and saved requests and computes paired changes, engineering outcomes, and response counts.

The archived runner requires Python 3.10 or later, Git, `jsonschema`, and the recorded Codex CLI version (`0.179.0-alpha.5.1`) with ChatGPT subscription authentication. The registered model was `gpt-6.1-sol` with medium reasoning. These are historical settings. Access to that CLI build and model can vary.

```sh
python -m pip install -r requirements.txt
python -B experiments/run.py smoke /path/to/authorized-snapshot SNAPSHOT_SHA256
python -B experiments/run.py evaluation /path/to/authorized-snapshot SNAPSHOT_SHA256
python -B experiments/score.py /path/to/authorized-snapshot SNAPSHOT_SHA256
```

Run from the root of a clean checkout with an upstream at the same commit. The input directory lives outside the checkout. The runner verifies `freeze.json` against the supplied SHA-256 and checks each frozen input. The first two commands make model calls and create new attempt directories. The scoring command reads saved attempts and makes no model calls.

Full reruns require authorized access to the original snapshot. Public readers can inspect the [aggregate outcomes](../results/posteda-summary.json) and compare the reported counts with the [experiment report](../reports/posteda-reference-swap.md).

## Retrospective analyses

Run the commands below from the repository root with Python 3.10 or later. These scripts use the standard library and make no judge calls. With no arguments they check published counts and denominators. An independent rescore needs the restricted PostEDA CSV export. Use the same command with `--data /path/to/authorized/data` to recompute the JSON and check exact equality. Add `--write` only when intentionally regenerating the published aggregate.

The input `attempts.csv` contains one row per attempt keyed by `run`, including series, target, condition, block, mode, scope, status, truth, engineering outcome, individual criterion verdicts and the six-check reduction (`fold`). `criteria.csv` holds one row per run and requirement. `evidence.csv` holds the preliminary cumulative evidence levels. `replay.csv` holds alternative decisions from verified GDS measurements. Keep all four files outside the checkout.

The follow-ups used gpt-6-luna with medium reasoning, Codex CLI 0.179.0-alpha.5.1 for S2–S4 and 0.180.0-alpha.5.1 thereafter. Analysis excludes archival configurations outside this scope. Technical statuses remain in the attempt counts. In outcome histograms, absent classes have count zero. UNKNOWN counts against correctness. Each conflict compares the direct engineering verdict with the six-check reduction. Any failed core check implies FAIL, six passes imply PASS, and all other combinations imply UNKNOWN.

| Series | Public check | CSV inputs in addition to attempts |
| --- | --- | --- |
| S2–S4 | `python -B experiments/repeatability.py` | criteria.csv |
| S5–S7 | `python -B experiments/finals.py` | evidence.csv |
| P01, P05, P13 | `python -B experiments/geometry.py` | criteria.csv, geometry40.csv, offset32.csv |
| P02, P03, P14 | `python -B experiments/format.py` | None |
| P04 and S7 replay | `python -B experiments/transfer.py` | real11.csv, replay.csv |

Run all public checks with `python -B experiments/verify_all.py`. Add `--data /path/to/authorized/data` to compare each published summary with a fresh calculation from the restricted export. The ledger counts each original attempt once and excludes offline replays and smoke checks.

The geometry script uses `geometry40.csv` (case, group, measured areas, area label and DRC count) and `offset32.csv` (variant, neighbor height, target layer area and DRC count). The transfer script uses `real11.csv` to identify which numerical requirements each submitted layout violated. The checks use restricted measurements and normalized records. They do not execute the EDA software or verify the source layouts from public data.
