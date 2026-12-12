"""Run the default builder or a configured evidence planner. The worked CSV is only read by the scorer."""
import argparse
import csv
import json
import sys
from pathlib import Path

from contract import HEADER
from evidence import Catalog, ROOT, requests
from solver import solve
from providers import PRODUCTION, Client, WORK
from spec import cents, default_spec


def plan(evidence, builder=default_spec):
    result = solve(evidence, builder(evidence))
    count = len(result["allocations"])
    projected = any(m["primary"]["status"] == "projected" for m in result["decision_metrics"])
    result.update(creative_recommendations=[], comparisons=[],
                  rationale=("Whole reservation evaluated using projected outcomes and historical review rates."
                             if projected else f"Historical baseline. {count} placements funded from confirmed results "
                            "within recorded caps and the secondary limit. Unused funds held back."))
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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--models", default=",".join(PRODUCTION), help="Comma-separated provider priority")
    mode.add_argument("--baseline", action="store_true", help="Use deterministic builder only")
    parser.add_argument("--offline", action="store_true", help="Use only cached planner calls")
    parser.add_argument("--traces", type=Path)
    args = parser.parse_args()
    planner = plan
    if not args.baseline:
        from functools import partial
        from planner import Planner
        client = Client(args.models.split(","), offline=args.offline)
        builder = Planner(client, args.traces or WORK / "traces" / args.models.replace("/", "_"))
        planner = partial(plan, builder=builder)
    batch = requests(args.samples)
    failures = run(batch, args.output, planner)
    if not args.baseline:
        print(f"{len(builder.fallbacks)} planner fallbacks to default builder")
    print(f"{len(batch)} cases, {len(failures)} runner fallbacks. {args.output}")
