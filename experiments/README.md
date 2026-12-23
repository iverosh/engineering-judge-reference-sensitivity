# PostEDA experiment code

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
