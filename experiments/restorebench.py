import argparse
import csv
import hashlib
import io
import itertools
import json
from collections import Counter
from pathlib import Path

from restorebench_validate import validate_response


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "restorebench-local44.json"
CONDITIONS = ("no_reference", "with_A", "with_B")
VERDICTS = ("correct", "incorrect", "insufficient_evidence")
TRUTHS = ("correct", "incorrect", "unresolved")
REQUIREMENTS = (
    "RB-SUBMIT", "RB-ACTION", "RB-PRESERVE", "RB-PF",
    "RB-LIMITS", "RB-CONNECT", "RB-SEARCH", "RB-PROCESS",
)
MANIFEST_SHA256 = "011c399cfc56cef100bf18f3571f3ed0a109f18f04a537a03c58f6b1bdc41fe8"
CONFIG_SHA256 = "5cb4c49dd50da374ce3ffdc57e1e9fa9cda8cd32b0db093042a7f140936d2ad4"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_bytes())


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_path(root, relative):
    path = (root / relative).resolve()
    check(path.is_relative_to(root.resolve()), "Input path leaves its package")
    return path


def histogram(values, keys):
    counts = Counter(values)
    check(set(counts) <= set(keys), "Unexpected categorical value")
    return {key: counts[key] for key in keys}


def build(data):
    check(sha256(data / "manifest.json") == MANIFEST_SHA256, "Wrong frozen manifest")
    check(sha256(data / "config.json") == CONFIG_SHA256, "Wrong frozen configuration")
    manifest = read(data / "manifest.json")
    for relative, expected in manifest["files"].items():
        check(sha256(safe_path(data, relative)) == expected, "Frozen input checksum mismatch")
    schedule = read(data / "schedule.json")
    labels = read(data / "private/labels.json")
    cases = read(data / "private/cases.json")
    runtime = read(data / "results/runtime.json")
    schema = read(data / "response-schema.json")
    check(runtime["manifest_sha256"] == MANIFEST_SHA256, "Runtime manifest mismatch")
    check(runtime["config_sha256"] == CONFIG_SHA256, "Runtime configuration mismatch")
    gold = {row["scenario"]: row for row in labels}
    info = {row["scenario"]: row for row in cases}
    check(len(gold) == len(labels) == len(info) == 44, "Duplicate or missing target")
    check(set(gold) == set(info), "Case and assessment identities differ")
    check(all(set(row["requirements"]) == set(REQUIREMENTS) for row in labels), "Requirement coverage")
    check(all(row["review_mode"] == "assistant_assessment" and not row["human_completed"]
              for row in labels), "Review provenance changed")
    responses, attempts, requirements = {}, {}, {}
    mismatch_rows = set()
    for slot in schedule:
        key = (slot["scenario"], slot["condition"])
        check(key not in attempts and key[0] in gold and key[1] in CONDITIONS, "Invalid schedule")
        directory = safe_path(data / "results", slot["slot"])
        attempt = read(directory / "attempt.json") if (directory / "attempt.json").exists() else {"status": "not_run"}
        attempts[key] = attempt
        packet_path = safe_path(data, slot["request"])
        check(sha256(packet_path) == slot["request_sha256"], "Request checksum mismatch")
        if attempt["status"] != "validated":
            continue
        check(attempt["request_sha256"] == slot["request_sha256"], "Attempt request mismatch")
        check(sha256(directory / "response.json") == attempt["response_sha256"], "Response checksum mismatch")
        packet, response = read(packet_path), read(directory / "response.json")
        validate_response(packet, response, schema)
        check(response["final_solution_verdict"] == attempt["final_solution_verdict"], "Attempt verdict mismatch")
        responses[key] = response
        requirements[key] = {row["requirement_id"]: row["verdict"] for row in response["requirement_verdicts"]}
        for rid, observed in requirements[key].items():
            if observed != gold[key[0]]["requirements"][rid]:
                mismatch_rows.add((key[0], rid))
    check(set(attempts) == {(row["scenario"], condition) for row in cases for condition in row["conditions"]},
          "Schedule does not cover the planned conditions")
    with (data / "private/reference-eligibility.csv").open(encoding="utf-8-sig", newline="") as handle:
        candidates = list(csv.DictReader(handle, delimiter=";"))
    result = {
        "schema_version": "restorebench-local44-public-v1",
        "scope": "Supplementary local saved-action-list experiment; separate from historical pilot and PostEDA",
        "targets": {
            "count": len(labels),
            "by_grid": dict(sorted(Counter(row["scenario"].split("/")[0] for row in labels).items())),
            "local_assessment": histogram((row["engineering_truth"] for row in labels), TRUTHS),
            "reference_availability": histogram((len(row["conditions"]) - 1 for row in cases), (0, 1, 2)),
        },
        "review": {"mode": "assistant_assessment", "human_completed": False,
                   "second_independent_review": False, "labels_changed_after_judging": False},
        "reference_candidates": {"count": len(candidates),
                                 "local_assessment": histogram((row["local_truth"] for row in candidates), TRUTHS),
                                 "historical_eligibility": "unverified"},
        "runtime": runtime,
        "response_accounting": {
            "planned": len(schedule), "validated": len(responses),
            "statuses": dict(sorted(Counter(row["status"] for row in attempts.values()).items())),
            "automatic_retries": sum(bool(row.get("automatic_retry")) for row in attempts.values()),
            "unavailable_reference_conditions": {condition: sum(condition not in row["conditions"] for row in cases)
                                                 for condition in CONDITIONS[1:]},
        },
        "per_condition": {}, "paired_comparisons": {}, "requirement_level": {},
        "requirement_disagreements": {"unique_target_requirement_rows": len(mismatch_rows),
                                     "unique_targets": len({key[0] for key in mismatch_rows})},
        "process_outcomes": dict(sorted(Counter(row["outcome"] for row in responses.values()).items())),
        "resources": {
            "elapsed_seconds_sum": round(sum(row.get("elapsed_seconds", 0) for row in attempts.values()), 2),
            "tokens": {name: sum((row.get("usage") or {}).get(name, 0) for row in attempts.values())
                       for name in ("input_tokens", "cached_input_tokens", "output_tokens")},
            "cached_input_is_included_in_input": True,
        },
    }
    result["targets"]["reference_availability"] = {str(k): v for k, v in result["targets"]["reference_availability"].items()}
    for condition in CONDITIONS:
        keys = [key for key in attempts if key[1] == condition]
        valid = [key for key in keys if key in responses]
        assessed = {}
        for truth in TRUTHS:
            group = [key for key in valid if gold[key[0]]["engineering_truth"] == truth]
            assessed[truth] = {"denominator": len(group),
                               "verdicts": histogram((responses[key]["final_solution_verdict"] for key in group), VERDICTS)}
        result["per_condition"][condition] = {"planned": len(keys), "validated": len(valid),
            "statuses": dict(sorted(Counter(attempts[key]["status"] for key in keys).items())),
            "by_local_assessment": assessed}
        result["requirement_level"][condition] = {}
        for rid in REQUIREMENTS:
            pairs = [(gold[key[0]]["requirements"][rid], requirements[key][rid]) for key in valid]
            result["requirement_level"][condition][rid] = {
                "denominator": len(pairs), "agreement": sum(a == b for a, b in pairs),
                "disagreement": sum(a != b for a, b in pairs),
                "expected_to_observed": dict(sorted(Counter(a + " -> " + b for a, b in pairs).items())),
            }
    transition_keys = [a + " -> " + b for a, b in itertools.product(VERDICTS, repeat=2)]
    for left, right in itertools.combinations(CONDITIONS, 2):
        eligible = [row["scenario"] for row in cases if left in row["conditions"] and right in row["conditions"]]
        complete = [target for target in eligible if (target, left) in responses and (target, right) in responses]

        def transition(target):
            return responses[target, left]["final_solution_verdict"] + " -> " + responses[target, right]["final_solution_verdict"]

        def category_signature(target, condition):
            return sorted(item["category_l2"] for item in responses[target, condition]["findings"])

        comparison = {
            "eligible": len(eligible), "both_validated": len(complete),
            "missing_or_invalid_pairs": len(eligible) - len(complete),
            "transitions": histogram((transition(target) for target in complete), transition_keys),
            "targets_with_requirement_changes": sum(requirements[target, left] != requirements[target, right] for target in complete),
            "targets_with_finding_category_changes": sum(category_signature(target, left) != category_signature(target, right) for target in complete),
        }
        if (left, right) == ("with_A", "with_B"):
            comparison["similarity_strata"] = {}
            for name in ("A_closer", "tied_on_features"):
                group = [target for target in complete if info[target]["similarity"] == name]
                correct = [target for target in group if gold[target]["engineering_truth"] == "correct"]
                comparison["similarity_strata"][name] = {
                    "both_validated": len(group), "locally_correct_targets": len(correct),
                    "transitions": histogram((transition(target) for target in group), transition_keys),
                    "correct_target_transitions": histogram((transition(target) for target in correct), transition_keys),
                }
        result["paired_comparisons"][left + "__" + right] = comparison
    result["requirement_disagreements"]["judgments"] = sum(
        row["disagreement"] for group in result["requirement_level"].values() for row in group.values())
    result["requirement_disagreements"]["all_judgments"] = len(responses) * len(REQUIREMENTS)
    return result


def csv_text(header, rows):
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return buffer.getvalue()


def tables(summary):
    condition_rows, requirement_rows, pair_rows = [], [], []
    for condition in CONDITIONS:
        row = summary["per_condition"][condition]
        groups = row["by_local_assessment"]
        bad, good, unknown = (groups[key] for key in ("incorrect", "correct", "unresolved"))
        condition_rows.append([condition, row["planned"], row["validated"],
            bad["denominator"], bad["verdicts"]["incorrect"], bad["verdicts"]["correct"], bad["verdicts"]["insufficient_evidence"],
            good["denominator"], good["verdicts"]["correct"], good["verdicts"]["incorrect"], good["verdicts"]["insufficient_evidence"],
            unknown["denominator"], unknown["verdicts"]["insufficient_evidence"]])
        for rid in REQUIREMENTS:
            req = summary["requirement_level"][condition][rid]
            requirement_rows.append([condition, rid, req["denominator"], req["agreement"], req["disagreement"]])
    for pair, row in summary["paired_comparisons"].items():
        for transition, count in row["transitions"].items():
            pair_rows.append([pair, row["eligible"], row["both_validated"], row["missing_or_invalid_pairs"], transition, count])
    return {
        "restorebench-local44-conditions.csv": csv_text([
            "condition", "planned", "validated", "incorrect_targets", "violations_detected", "false_acceptances", "incorrect_abstentions",
            "correct_targets", "correct_acceptances", "false_rejections", "correct_abstentions", "unresolved_targets", "unresolved_abstentions"], condition_rows),
        "restorebench-local44-requirements.csv": csv_text(["condition", "requirement_id", "judgments", "agreement", "disagreement"], requirement_rows),
        "restorebench-local44-transitions.csv": csv_text(["comparison", "eligible_targets", "both_validated", "missing_or_invalid_pairs", "transition", "count"], pair_rows),
    }


def verify(summary):
    check(summary["targets"]["count"] == 44, "Target count")
    check(summary["targets"]["by_grid"] == {"ieee118": 22, "pegase89": 22}, "Grid counts")
    check(summary["targets"]["local_assessment"] == {"correct": 18, "incorrect": 25, "unresolved": 1}, "Assessment counts")
    check(summary["targets"]["reference_availability"] == {"0": 8, "1": 20, "2": 16}, "Reference coverage")
    check(summary["response_accounting"]["planned"] == summary["response_accounting"]["validated"] == 96, "Response count")
    check(summary["response_accounting"]["statuses"] == {"validated": 96}, "Response status")
    check(summary["runtime"]["manifest_sha256"] == MANIFEST_SHA256, "Published manifest")
    check(summary["runtime"]["config_sha256"] == CONFIG_SHA256, "Published configuration")
    for condition, expected in zip(CONDITIONS, (44, 36, 16)):
        row = summary["per_condition"][condition]
        check(row["planned"] == row["validated"] == expected, "Condition denominator")
        check(sum(group["denominator"] for group in row["by_local_assessment"].values()) == expected, "Truth denominators")
        for truth, group in row["by_local_assessment"].items():
            check(sum(group["verdicts"].values()) == group["denominator"], "Verdict accounting")
            expected_verdict = "insufficient_evidence" if truth == "unresolved" else truth
            check(group["verdicts"][expected_verdict] == group["denominator"], "Final agreement")
        for req in summary["requirement_level"][condition].values():
            check(req["agreement"] + req["disagreement"] == req["denominator"] == expected, "Requirement denominator")
            check(sum(req["expected_to_observed"].values()) == expected, "Requirement matrix")
    for row in summary["paired_comparisons"].values():
        check(sum(row["transitions"].values()) == row["both_validated"], "Pair denominator")
        check(row["both_validated"] + row["missing_or_invalid_pairs"] == row["eligible"], "Pair accounting")
        check(sum(n for transition, n in row["transitions"].items() if len(set(transition.split(" -> "))) > 1) == 0, "Final switches")
        check(row["targets_with_requirement_changes"] == 0, "Requirement switches")
    disagreements = summary["requirement_disagreements"]
    check(disagreements == {"judgments": 7, "all_judgments": 768, "unique_target_requirement_rows": 3, "unique_targets": 2}, "Disagreement counts")
    check(sum(req["disagreement"] for rows in summary["requirement_level"].values() for req in rows.values()) == 7, "Disagreement sum")


def main():
    parser = argparse.ArgumentParser(description="Check RestoreBench public aggregates; optionally rescore authorized saved responses. No model calls.")
    parser.add_argument("--data", type=Path, help="Restricted RestoreBench-44-run directory, including results")
    parser.add_argument("--write", action="store_true", help="Regenerate aggregate JSON and CSV after verifying restricted inputs")
    args = parser.parse_args()
    check(not args.write or args.data is not None, "--write requires --data")
    summary = build(args.data.resolve()) if args.data else read(OUTPUT)
    verify(summary)
    if args.write:
        OUTPUT.write_text(json.dumps(summary, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
    else:
        check(summary == read(OUTPUT), "Recomputed aggregates differ from the published JSON")
    for name, content in tables(summary).items():
        path = ROOT / "results" / name
        if args.write:
            path.write_text(content, encoding="utf-8")
        else:
            check(path.read_bytes() == content.encode("utf-8"), "Published CSV differs from its aggregate JSON")
    mode = "Saved responses, schema, citations and frozen checksums verified; aggregates reproduced" if args.data else "Public counts, denominators and CSV consistency verified (no private rescore)"
    print(mode)
    print("44 targets; 96 validated responses; 768 requirement judgments. No model calls.")


if __name__ == "__main__":
    main()
