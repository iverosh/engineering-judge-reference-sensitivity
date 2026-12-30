"""Separate changes in the judge input from replay of archived criterion decisions."""
from collections import Counter

from followup import arms, check, contrast, groups, run, score, valid


def build(series, load):
    inventory = {r["target"]: r for r in load("real11")}
    main = [x for x in series["P04"] if x["scope"] == "main"]
    h2 = [x for x in series["P04"] if x["scope"] == "H2"]
    original = [x for x in series["S7"] if x["condition"] == "B"]
    baseline = [x for x in series["P04"] if x["condition"] == "raw"]
    check(Counter((r["target"], r["request_sha256"]) for r in original) ==
          Counter((r["target"], r["request_sha256"]) for r in baseline),
          "the archived prompts differ")

    def hits(r):
        layout = inventory[r["target"]]
        check(layout["truth"] == r["truth"] and layout["drc"] == "0", "ground truth")
        return any(layout[k] != "{}" and r[k] == "FAIL" for k in ("area", "count"))

    def diagnosis(rows):
        incorrect = [r for r in valid(rows) if r["truth"] == "FAIL"]
        return {
            "violations": len(incorrect),
            "criterion": sum(hits(r) for r in incorrect),
            "criterion_and_rejection": sum(hits(r) and r["engineering"] == "FAIL"
                                           for r in incorrect),
        }

    by_mode = groups(main, "condition")
    common = {(r["target"], r["block"]) for r in valid(by_mode["formula"])}
    matched = [x for x in valid(by_mode["raw"]) if (x["target"], x["block"]) in common]
    check(len(matched) == len(common), "unmatched measured prompts")
    archive = {x["source_id"]: x for x in valid(series["S7"]) if x["scope"] == "main"}
    replay = [x for x in load("replay") if x["batch"] == "old165" and x["case"] != "H2"]
    check(len(replay) == len(archive) == len({x["idx"] for x in replay}), "replay count")
    for x in replay:
        r = archive[x["idx"]]
        check((x["case"], x["truth"], x["direct"], x["fold"]) ==
              (r["target"], r["truth"], r["engineering"], r["fold"]), "replay mismatch")
    return {
        "P04": arms(main),
        "diagnostic": arms(h2),
        "diagnosis": {k: diagnosis(v) for k, v in by_mode.items()},
        "diagnostic_hits": {k: diagnosis(v) for k, v in groups(h2, "condition").items()},
        "matched_raw_against_formula": {"engineering": score(matched), **diagnosis(matched)},
        "raw_to_numbers": contrast(main, "raw", "numbers"),
        "raw_to_formula": contrast(main, "raw", "formula"),
        "numbers_to_formula": contrast(main, "numbers", "formula"),
        "S7_replay": {key: score(replay, key) for key in ("direct", "fold", "area", "count", "both")},
        "P06_incomplete_archive_status": dict(Counter(x["status"] for x in series["P06"])),
    }


def verify(d):
    check(sum(v["attempts"] for v in d["P04"].values()) == 90, "primary attempts")
    check(sum(v["attempts"] for v in d["diagnostic"].values()) == 9, "diagnostic attempts")
    check(d["raw_to_formula"] == dict(technical=2, both_correct=25, both_wrong=1,
                                      improved=1, worsened=1), "matched transfer")
    replay = d["S7_replay"]
    for k in ("direct", "fold", "area", "count", "both"):
        x = replay[k]
        check(sum(x["valid_layout"].values()) == sum(x["violating_layout"].values()) == 74,
              "unbalanced replay")
    check([replay[k]["correct"] for k in ("direct", "fold", "area", "count", "both")]
          == [129, 129, 135, 143, 147], "replay results")
    check(d["P06_incomplete_archive_status"] == {"valid": 5, "quota": 5}, "quota status")


if __name__ == "__main__":
    run("transfer", {"P04": 99, "S7": 165, "P06": 10}, build, verify)
