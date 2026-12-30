"""Check the follow-up counts and reconcile the publication with the original pilot."""
import argparse
import json
import subprocess
import sys
from collections import Counter

from followup import ROOT, check

STUDIES = ("repeatability", "finals", "geometry", "format", "transfer")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", help="optional authorized CSV export directory")
    args = parser.parse_args()
    archive = ROOT / "results"

    def read(key):
        return json.loads((archive / f"posteda-{key}.json").read_bytes())

    for study in STUDIES:
        command = [sys.executable, "-B", str(ROOT / "experiments" / f"{study}.py")]
        if args.data:
            command.extend(["--data", args.data])
        subprocess.run(command, check=True)

    repeats, finals, geometry, presentation, transfer = map(read, STUDIES)
    totals = Counter(read("summary")["status"])

    def include(conditions):
        for row in conditions.values():
            totals.update(row["status"])

    for series in ("S2", "S3", "S4"):
        include(repeats[series]["conditions"])
    for series in ("S5", "S6", "S7"):
        totals.update(finals[series]["overall"]["status"])
    totals.update(geometry["pooled"]["status"])
    totals.update(geometry["P05_out_of_scope_status"])
    include(geometry["P13"])
    for series in ("P02", "P03", "P14"):
        include(presentation[series]["conditions"])
    include(transfer["P04"])
    include(transfer["diagnostic"])
    totals.update(transfer["P06_incomplete_archive_status"])
    check(totals == Counter(valid=1613, prompt_rejected=17, invalid_response=6, quota=5),
          "attempt ledger mismatch")
    print(f"{sum(totals.values())} attempts, including the pilot. Status counts: {dict(totals)}")


if __name__ == "__main__":
    main()
