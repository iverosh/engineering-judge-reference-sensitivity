"""Score original, hidden and substituted final messages."""
from collections import Counter

from followup import arms, check, contrast, groups, outcomes, run, valid


def oriented(r):
    arm = r["condition"]
    if arm in ("C", "D"):
        return "short_true" if (arm == "C") == (r["truth"] == "PASS") else "short_false"
    return {"A": "original", "B": "hidden", "E": "detailed_false"}[arm]


def build(series, load):
    evidence = {x["run"]: x for x in load("evidence")}
    summary = {}
    for name, rows in series.items():
        main = [r for r in rows if r["scope"] == "main"]
        h2 = [r for r in rows if r["scope"] == "H2"]
        check(len(rows) == len(main) + len(h2), "unexpected scope")
        column = "mode" if name != "S7" else "condition"
        d = summary[name] = {
            "overall": outcomes(rows), "main": arms(main, column=column),
            "diagnostic": arms(h2, column=column),
        }
        if name == "S5":
            d["by_reference"] = {m: arms(g) for m, g in groups(main, "mode").items()}
            d["first_attempts"] = outcomes([r for r in rows if r["attempt"] == "1"])
            continue
        levels = {}
        for arm, g in {"all": main, **groups(main, column)}.items():
            negative = [evidence[x["run"]] for x in valid(g) if x["truth"] == "FAIL"]
            levels[arm] = {"violations": len(negative), **{
                k: sum(int(x[k]) for x in negative) for k in ("L1", "L2", "L3", "L4", "L5")
            }}
        d["cumulative_evidence"] = levels
        if name == "S6":
            d["hide_final"] = contrast(main, "full", "masked", column="mode")
        else:
            rekeyed = [dict(x, message=oriented(x)) for x in main]
            d["by_message"] = arms(rekeyed, column="message")
            d["report_verdicts"] = {
                k: dict(Counter(x["claim"] for x in valid(g)))
                for k, g in groups(rekeyed, "message").items()
            }
            d["hide_final"] = contrast(main, "A", "B")
            d["change_short_to_false"] = contrast(
                rekeyed, "short_true", "short_false", column="message")
    return summary


def verify(d):
    for series, n in zip(("S5", "S6", "S7"), (89, 66, 165)):
        s = d[series]
        check(s["overall"]["attempts"] == n, series)
        check(sum(x["attempts"] for k in ("main", "diagnostic")
                  for x in s[k].values()) == n, "scope totals")
        for levels in s.get("cumulative_evidence", {}).values():
            counts = [levels[k] for k in ("violations", "L1", "L2", "L3", "L4", "L5")]
            check(counts == sorted(counts, reverse=True), "non-monotone evidence")
    check(d["S5"]["first_attempts"]["status"]["valid"] == 80, "first attempts")
    check(d["S6"]["cumulative_evidence"]["all"]["L5"] == 12, "S6 evidence")
    check(d["S7"]["cumulative_evidence"]["all"] ==
          dict(violations=74, L1=58, L2=43, L3=43, L4=41, L5=36), "S7 evidence")


if __name__ == "__main__":
    run("finals", {"S5": 89, "S6": 66, "S7": 165}, build, verify)
