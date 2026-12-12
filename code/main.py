"""Run the model-free foundation. The worked CSV is only read by the scorer."""
import argparse
import csv
import json
import sys
from pathlib import Path

from contract import HEADER
from evidence import Catalog, ROOT, requests
from solver import solve
from spec import cents, default_spec


def plan(evidence, builder=default_spec):
    result = solve(evidence, builder(evidence))
    count = len(result["allocations"])
    result.update(creative_recommendations=[], comparisons=[],
                  rationale=f"Historical baseline. {count} placements funded from confirmed results "
                            "within recorded caps and the secondary limit. Unused funds held back.")
    return result


def serialize(request, result):
    balance = result["unallocated_cents"]
    row = dict(case_id=request["case_id"], unallocated_budget_usd=f"{balance // 100}.{balance % 100:02}",
               rationale=result["rationale"])
    for column in HEADER:
        if column.endswith("_json"):
            row[column] = json.dumps(result[column[:-5]], ensure_ascii=False,
                                     separators=(",", ":"), allow_nan=False)
    return row


def run(batch, output, planner=plan):
    catalog = Catalog()
    failures = []
    with open(output, "w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for request in batch:
            try:
                row = serialize(request, planner(catalog.packet(request)))
            except Exception as exc:
                diagnostic = f"Fallback for {request['case_id']} ({type(exc).__name__}). Full budget held."
                print(diagnostic, file=sys.stderr)
                failures.append(request["case_id"])
                row = serialize(request, dict(unallocated_cents=cents(request["budget_usd"]),
                    allocations=[], decision_metrics=[], creative_recommendations=[],
                    comparisons=[], evidence_refs=[], rationale=diagnostic))
            writer.writerow(row)
    return failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", action="store_true")
    parser.add_argument("--output", type=Path, default=ROOT / "output.csv")
    args = parser.parse_args()
    batch = requests(args.samples)
    failures = run(batch, args.output)
    print(f"{len(batch)} cases, {len(failures)} fallbacks. {args.output}")
