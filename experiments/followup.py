"""Common scoring helpers for the archived PostEDA follow-ups. No judge calls."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {"PASS", "FAIL", "UNKNOWN"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def groups(rows, key):
    result = defaultdict(list)
    for row in rows:
        result[row[key]].append(row)
    return dict(sorted(result.items()))


def valid(rows):
    return [r for r in rows if r["status"] == "valid"]


def score(rows, key="engineering"):
    good = [r for r in rows if r["truth"] == "PASS"]
    bad = [r for r in rows if r["truth"] == "FAIL"]
    check(len(good) + len(bad) == len(rows), "unresolved ground truth")
    check(all(r[key] in LABELS for r in rows), "invalid prediction")
    return {
        "valid_layout": dict(Counter(r[key] for r in good)),
        "violating_layout": dict(Counter(r[key] for r in bad)),
        "correct": sum(r[key] == r["truth"] for r in rows),
    }


def outcomes(rows, area=False):
    v = valid(rows)
    out = {
        "attempts": len(rows),
        "status": dict(Counter(r["status"] for r in rows)),
        "engineering": score(v),
        "conflicts": sum(r["engineering"] != r["fold"] for r in v),
    }
    if area:
        out["area"] = score(v, "area")
    return out


def arms(rows, area=False, column="condition"):
    return {k: outcomes(g, area) for k, g in groups(rows, column).items()}


def contrast(rows, left, right, key="engineering", column="condition"):
    """Match within a target and repetition, retaining technical gaps."""
    pairs = defaultdict(dict)
    for r in rows:
        arm = r[column]
        if arm in (left, right):
            pair = pairs[r["target"], r["block"]]
            check(arm not in pair, "duplicate paired observation")
            pair[arm] = r
    counts = Counter()
    for pair in pairs.values():
        check(len(pair) == 2, "missing attempt")
        a, b = pair[left], pair[right]
        check(a["truth"] == b["truth"], "mismatched truth")
        if len(valid([a, b])) < 2:
            counts["technical"] += 1
        else:
            before, after = a[key] == a["truth"], b[key] == b["truth"]
            counts[("both_correct" if before else "both_wrong") if before == after
                   else ("improved" if after else "worsened")] += 1
    return dict(counts)


def validate(node):
    if isinstance(node, dict):
        if "attempts" in node:
            check(sum(node["status"].values()) == node["attempts"], "status count")
            n = node["status"].get("valid", 0)
            for key in ("engineering", "area"):
                if key not in node:
                    continue
                x = node[key]
                good, bad = x["valid_layout"], x["violating_layout"]
                check(set(good) | set(bad) <= LABELS, "unexpected class")
                check(sum(good.values()) + sum(bad.values()) == n, "denominator")
                check(good.get("PASS", 0) + bad.get("FAIL", 0) == x["correct"], "correct")
            check(0 <= node.get("conflicts", 0) <= n, "conflict count")
        for child in node.values():
            validate(child)


def run(name, sizes, build, verify):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, help="authorized CSV export outside checkout")
    parser.add_argument("--write", action="store_true", help="regenerate aggregate JSON")
    args = parser.parse_args()
    path = ROOT / "results" / f"posteda-{name}.json"
    if args.write and not args.data:
        parser.error("--write requires --data")
    if args.data:
        check(not args.data.resolve().is_relative_to(ROOT), "keep private files outside git")

        def load(table):
            with (args.data / (table + ".csv")).open(encoding="utf-8-sig", newline="") as f:
                return list(csv.DictReader(f))

        rows = [r for r in load("attempts") if r["series"] in sizes]
        check(len({r["run"] for r in rows}) == len(rows), "duplicate attempt")
        check(Counter(r["series"] for r in rows) == sizes, "incomplete export")
        data = build(groups(rows, "series"), load)
        validate(data)
        verify(data)
        if args.write:
            path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        check(data == json.loads(path.read_bytes()), "published output differs")
    stored = json.loads(path.read_bytes())
    validate(stored)
    verify(stored)
    print(path.name, "verified against CSV" if args.data else "aggregate checks passed")
