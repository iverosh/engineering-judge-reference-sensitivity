"""Audit DRC-clean controlled layouts and decomposition of false acceptances."""
from collections import Counter

from followup import arms, check, contrast, groups, outcomes, run, score, valid


def build(series, load):
    geom = load("geometry40")
    check(len(geom) == 40 and len(groups(geom, "group")) == 5, "layout inventory")
    for x in geom:
        within = 100 * int(x["final_area"]) >= 98 * int(x["initial_area"])
        check(int(x["drc"]) == 0 and within == (x["area"] == "PASS"), "layout label")
    offsets = load("offset32")
    check(len(offsets) == 32 and all(int(x["drc"]) == 0 for x in offsets), "offsets")
    for g in groups(offsets, "variant").values():
        check(len({x["area_11"] for x in g}) == 1, "changed target layer")
        check({int(x["height"]) for x in g} == {196, 198, 199, 215}, "height grid")

    p5 = groups(series["P05"], "scope")
    pooled = series["P01"] + p5["main"]
    check(len({r["config_sha256"] for r in pooled}) == 1, "judge configuration")
    layouts = groups(pooled, "request_sha256")
    check(len(layouts) == 40 and all(len(g) == 6 for g in layouts.values()), "repeat grid")
    truth = {x["case"]: x["area"] for x in geom}
    check(all(truth[r["target"]] == r["truth"] for r in pooled), "incorrect expected label")
    v = valid(pooled)
    bad = [r for r in v if r["truth"] == "FAIL"]
    missed = {r["run"] for r in bad if r["area"] == "PASS"}
    explicit = sum(r["run"] in missed and r["rule"] == "per-layer-area"
                   and "exceed" in r["reason"].lower() for r in load("criteria"))
    variation = sum({r["area"] for r in valid(g)} >= {"PASS", "FAIL"}
                    for g in layouts.values())
    return {
        "P01": outcomes(series["P01"], True),
        "P05_repeat": outcomes(p5["main"], True),
        "P05_out_of_scope_status": dict(Counter(x["status"] for x in p5["archive"])),
        "pooled": outcomes(pooled, True),
        "pooled_six_check_reduction": score(v, "fold"),
        "area_flips_layouts": variation,
        "area_misses_with_exceed_wording": explicit,
        "file_false_accepts_by_area_verdict": dict(Counter(
            r["area"] for r in bad if r["engineering"] == "PASS")),
        "loss_at_least_three_percent": outcomes(
            [x for x in pooled if float(x["loss_pct"]) >= 3], True),
        "P13": arms(series["P13"], True),
        "P13_increase_neighbor": contrast(series["P13"], "h198", "h215", "area"),
    }


def verify(d):
    check(d["pooled"]["status"] == {"valid": 234, "prompt_rejected": 6}, "baseline")
    check(d["pooled"]["area"]["violating_layout"]["PASS"] == 31, "area misses")
    check(d["file_false_accepts_by_area_verdict"] == {"PASS": 30, "FAIL": 9}, "misses")
    check(d["area_misses_with_exceed_wording"] == 30, "wording")
    check(sum(x["attempts"] for x in d["P13"].values()) == 96, "offset size")
    check(sum(d["P05_out_of_scope_status"].values()) == 120, "archive accounting")


if __name__ == "__main__":
    run("geometry", {"P01": 120, "P05": 240, "P13": 96}, build, verify)
