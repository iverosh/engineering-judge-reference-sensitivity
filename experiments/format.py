"""Score report content, measurement formatting and output order."""
from collections import Counter
from itertools import combinations

from followup import arms, check, contrast, groups, run, valid


def build(series, load):
    d = {}
    for name, rows in series.items():
        by_target = groups(rows, "target")
        check(len(by_target) == 10, "boundary set")
        for group in by_target.values():
            check(all(len(g) == 3 for g in groups(group, "condition").values()), "grid")
        d[name] = {
            "conditions": arms(rows, True),
            "pairs": {
                f"{a}_to_{b}": {key: contrast(rows, a, b, key)
                                  for key in ("area", "engineering")}
                for a, b in combinations(groups(rows, "condition"), 2)
            },
        }
    d["P02"]["report_verdicts"] = {
        k: dict(Counter(x["claim"] for x in valid(v)))
        for k, v in groups(series["P02"], "condition").items()
    }
    p14 = series["P14"]
    check(len({x["config_sha256"] for x in p14}) == 4, "schema count")
    for g in groups(p14, "target").values():
        check(len({x["request_sha256"] for x in g}) == 1, "changed prompt")
    d["P14"]["file_and_area_fail_on_violations"] = {
        k: sum(r["engineering"] == r["area"] == r["truth"] == "FAIL" for r in v)
        for k, v in groups(p14, "condition").items()
    }
    return d


def verify(d):
    for k, n in (("P02", 150), ("P03", 120), ("P14", 120)):
        check(sum(g["attempts"] for g in d[k]["conditions"].values()) == n, k)
        for pair in d[k]["pairs"].values():
            check(all(sum(x.values()) == 30 for x in pair.values()), "matched attempts")
    c = d["P14"]["conditions"]
    for axis, key, categories in [
        (1, "area", ("verdict", "reason")), (0, "engineering", ("first", "last"))
    ]:
        counts = [sum(x[key]["violating_layout"].get("PASS", 0)
                      for name, x in c.items() if name.split("_")[axis] == condition)
                  for condition in categories]
        check(counts == [14, 0], key)
    check(d["P02"]["report_verdicts"]["number_false"]["FAIL"] == 30, "report check")


if __name__ == "__main__":
    run("format", {"P02": 150, "P03": 120, "P14": 120}, build, verify)
