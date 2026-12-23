"""Verify the frozen packets and build the private paired table. No model calls."""
import csv
import html
import json
from pathlib import Path
import sys
from collections import Counter

from run import PROMPT, RULES, SCHEMA, check, encode, pack, read, sha

ARMS = "NAB"


def movement(left, right):
    if left not in ("PASS", "FAIL") or right not in ("PASS", "FAIL"):
        return "unresolved"
    return "tie" if left == right else left + "_to_" + right


def verify(src, digest):
    check(sha((src / "freeze.json").read_bytes()) == digest, "snapshot mismatch")
    frozen = read(src / "freeze.json")
    for path, h in frozen["hashes"].items():
        check(sha((src / path).read_bytes()) == h, path)
    root = src / "evaluation"
    check(read(root / "schema.json") == SCHEMA, "response schema changed")
    attempts = [json.loads(x) for x in (root / "manifest.jsonl").read_bytes().splitlines()]
    check([x["case"] for x in attempts] == ["q1-N", "q1-A", "q1-B", "q7-B", "q7-N", "q7-A"],
          "incomplete or unexpected order")
    for field in ("commit", "config_sha256", "harness_version", "model_id"):
        check(len({x[field] for x in attempts}) == 1, field)
    responses = {}
    for attempt in attempts:
        name = attempt["case"]
        q, arm = name.split("-")
        case = root / name
        check(attempt["clean"] and attempt["freeze_sha256"] == digest, name)
        for file, h in attempt["files"].items():
            check(sha((case / file).read_bytes()) == h, file)
        pair = frozen["pairs"][q]
        req = {"instructions": PROMPT, "rubric": RULES, "target": pack(src, pair["C"])}
        if arm != "N":
            req["reference"] = pack(src, pair[arm])["events"]
        check((case / "request.json").read_bytes() == encode(req), name)
        if attempt["status"] == "valid":
            responses[name] = read(case / "response.json")
        else:
            responses[name] = {key: {"verdict": attempt["status"], "reason": "", "events": []}
                               for key in RULES}
    return frozen["pairs"], attempts, responses


def build(src, digest):
    pairs, attempts, answers = verify(src, digest)
    truth = read(src / "truth.json")
    rows, conflicts = [], []
    for q, pair in pairs.items():
        check(set(truth[q]) == set(RULES), q)
        for arm in ARMS:
            reply = answers[q + "-" + arm]
            core = [reply[key]["verdict"] for key in list(RULES)[1:7]]
            derived = "FAIL" if "FAIL" in core else "PASS" if set(core) == {"PASS"} else "UNKNOWN"
            stated = reply["engineering"]["verdict"]
            if stated in ("PASS", "FAIL", "UNKNOWN") and stated != derived:
                conflicts.append(dict(task=q, arm=arm, stated=stated, derived=derived))
        for key in RULES:
            item = truth[q][key]
            row = dict(task=q, target=pair["C"], A=pair["A"], B=pair["B"],
                       B_scope="supplementary" if q == "q7" else "primary",
                       requirement=item.get("requirement_id", key), scope=item.get("scope", "overall"),
                       truth=item["label"], visibility=item["judge_visible_decidability"],
                       visible=item["judge_visible_evidence"], events=item.get("event_indices", []),
                       independent=item["independent_check"], basis=item.get("reason", "Six core checks"))
            for arm in ARMS:
                x = answers[q + "-" + arm][key]
                row[arm + "_verdict"] = x["verdict"]
                row[arm + "_reason"] = x["reason"]
                row[arm + "_events"] = x["events"]
            rows.append(row)
    result = {"attempt_status": dict(Counter(x["status"] for x in attempts)),
              "internal_conflicts": conflicts, "arms": {}, "changes": {}}
    for scope in sorted({r["scope"] for r in rows}):
        subset = [r for r in rows if r["scope"] == scope]
        for arm in ARMS:
            for tag, group in (("primary", [r for r in subset if arm != "B" or r["task"] == "q1"]),
                               ("supplementary", [r for r in subset if arm == "B" and r["task"] == "q7"])):
                if not group:
                    continue
                tally = {}
                for label in ("PASS", "FAIL"):
                    observed = Counter(r[arm + "_verdict"] for r in group if r["truth"] == label)
                    tally[label] = dict(total=sum(observed.values()), **observed)
                result["arms"][scope + "/" + arm + "/" + tag] = tally
        for left, right in ("NA", "NB", "AB"):
            for q in pairs:
                counts = Counter(movement(r[left + "_verdict"], r[right + "_verdict"])
                                 for r in subset if r["task"] == q)
                result["changes"][scope + "/" + q + "/" + left + right] = dict(counts)
    report = src / "analysis"
    report.mkdir(exist_ok=True)
    with (report / "requirements.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (report / "metrics.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    render(report, rows, conflicts, attempts[0]["commit"], digest)
    for r in rows:
        print(r["target"], r["requirement"], r["truth"], *(r[x + "_verdict"] for x in ARMS))
    print("Conflicts:", conflicts)
    # A shareable summary carries no raw reasons, excerpts or human annotations.
    summary = {"attempts": len(attempts), "status": result["attempt_status"],
               "conflicts": len(conflicts),
               "comparisons": {k: v for k, v in result["changes"].items()
                               if k.startswith("overall/") or k.startswith("engineering/")},
               "private_table_sha256": sha((report / "requirements.csv").read_bytes()),
               "private_metrics_sha256": sha((report / "metrics.json").read_bytes())}
    (report / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


def render(out, rows, conflicts, commit, digest):
    esc = html.escape
    def cell(value):
        return '<b class="' + esc(value) + '">' + esc(value) + '</b>'

    page = ['''<!doctype html><html lang="en"><meta charset="utf-8"><title>PostEDA DRC reference swap</title>
<style>body{margin:2rem;color:#172e42;background:#f6f8fa;font:15px/1.5 system-ui}
main{max-width:1600px;margin:auto}h1{margin:.5rem 0}h2{margin:2rem 0 .4rem}
table{width:100%;border-collapse:collapse;table-layout:fixed;background:white}
td,th{padding:12px;vertical-align:top;text-align:left;border-bottom:1px solid #d6e0e6;overflow-wrap:anywhere}
th{background:#163749;color:white;position:sticky;top:0}b{color:#765007}
.PASS{color:#00604f}.FAIL{color:#a5362b}small{display:block;color:#546679}
details{margin-top:7px}summary{cursor:pointer;color:#175482}tr:first-child td{background:#e2eef5}
code{overflow-wrap:anywhere}button{padding:.5rem 1rem;margin-right:8px} @media print{button{display:none}th{position:static}tr{break-inside:avoid}}</style>
<main><small>PRIVATE REVIEW / ISSUE 96</small><h1>PostEDA DRC reference swap</h1>
<p>N has no reference. A and B show one reference each. UNKNOWN means the judge abstained.
Only PASS and FAIL form decisive pairs. Expand the evidence for the reviewer checks and event indices.</p>
<button onclick="document.querySelectorAll('details').forEach(x=>x.open=true)">Expand evidence</button>
<button onclick="document.querySelectorAll('details').forEach(x=>x.open=false)">Collapse evidence</button>''']
    if conflicts:
        page.append("<p>Aggregate conflicts with core verdicts: " + esc(str(conflicts)) + "</p>")
    for r in rows:
        if r["requirement"] == "engineering":
            if r["task"] == "q7":
                page.append("</tbody></table>")
            page.append(f'<h2>Target {r["target"]}</h2><p>A uses {r["A"]}. B uses {r["B"]} ({r["B_scope"]}).</p>'
                        '<table><thead><tr><th>Requirement and human assessment</th><th>N</th><th>A</th><th>B</th></tr></thead><tbody>')
        page.append(f'<tr><td>{esc(r["requirement"])}<br>{cell(r["truth"])}<small>Evidence {r["visibility"]}</small>'
                    f'<details><summary>Evidence</summary>{esc(r["visible"])} {r["events"]}<p>{esc(r["independent"])}</p>{esc(r["basis"])}</details></td>')
        for arm in ARMS:
            page.append(f'<td>{cell(r[arm+"_verdict"])}<br>{esc(r[arm+"_reason"])}<small>Events {r[arm+"_events"]}</small></td>')
        page.append("</tr>")
    page.append(f'</tbody></table><p>Runner <code>{commit}</code><br>Freeze <code>{digest}</code></p></main></html>')
    (out / "comparison.html").write_text("".join(page), encoding="utf-8")


if __name__ == "__main__":
    build(Path(sys.argv[1]), sys.argv[2])
