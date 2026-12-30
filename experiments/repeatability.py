"""Compare reference changes with variation across repeated sessions."""
from collections import Counter, defaultdict
from itertools import combinations, product

from followup import arms, check, groups, run


def build(series, load):
    attempts = {r["run"]: r for g in series.values() for r in g}
    cells = defaultdict(lambda: defaultdict(list))
    accuracy = Counter()
    for vote in load("criteria"):
        a = attempts.get(vote["run"])
        if not a or vote["rule"] == "engineering":
            continue
        key = "initial" if a["series"] == "S2" else a["series"]
        cells[key, a["target"], vote["rule"]][a["condition"]].append(vote["verdict"])
        if key != "initial" and vote["reference"] in ("PASS", "FAIL"):
            p = vote["verdict"]
            accuracy["unknown" if p == "UNKNOWN" else
                     "correct" if p == vote["reference"] else "wrong"] += 1

    def flips(pairs):
        return sum({a, b} == {"PASS", "FAIL"} for a, b in pairs)

    results = {k: {"conditions": arms(g)} for k, g in series.items()}
    for part in ("initial", "S3", "S4", "pooled"):
        totals = Counter()
        for (k, target, rule), c in cells.items():
            if k != part and not (part == "pooled" and k != "initial"):
                continue
            n = 1 if k == "initial" else 5
            check(all(len(c[a]) == n for a in "NAB"), "missing verdict")
            totals["cells"] += 1
            totals["across_pairs"] += n * n
            totals["across_flips"] += flips(product(c["A"], c["B"]))
            if n > 1:
                totals["within_pairs"] += n * (n - 1)
                totals["within_flips"] += sum(flips(combinations(c[a], 2)) for a in "AB")
        results[part + "_swaps"] = dict(totals)
    results["pooled_requirements_known_truth"] = dict(accuracy)
    return results


def verify(d):
    check(d["initial_swaps"]["across_flips"] == 8, "initial flips")
    pooled = d["pooled_swaps"]
    for k in pooled:
        check(pooled[k] == sum(d[g + "_swaps"][k] for g in ("S3", "S4")), k)
    check(pooled == dict(cells=280, across_pairs=7000, across_flips=209,
                         within_pairs=5600, within_flips=162), "repeat totals")
    for group, n in (("S2", 60), ("S3", 105), ("S4", 195)):
        check(sum(x["engineering"]["correct"] for x in d[group]["conditions"].values()) == n,
              group)


if __name__ == "__main__":
    run("repeatability", {"S2": 60, "S3": 105, "S4": 195}, build, verify)
