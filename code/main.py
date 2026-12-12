"""Run the default builder or a configured evidence planner. The worked CSV is only read by the scorer."""

import argparse
import csv
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from contract import HEADER
from evidence import ROOT, Catalog, requests
from providers import REPLAY, PRODUCTION, WORK, Client, save
from solver import solve
from spec import cents, default_spec


def plan(evidence, builder=default_spec, writer=None):
    spec = builder(evidence)
    result = solve(evidence, spec)
    if writer is not None:
        return writer(evidence, spec, result)
    count = len(result["allocations"])
    projected = any(m["primary"]["status"] == "projected" for m in result["decision_metrics"])
    result.update(
        creative_recommendations=[],
        comparisons=[],
        rationale=(
            "Whole reservation evaluated using projected outcomes and historical review rates."
            if projected
            else f"Historical baseline. {count} placements funded from confirmed results "
            "within recorded caps and the secondary limit. Unused funds held back."
        ),
    )
    return result


def serialize(request, result):
    balance = result["unallocated_cents"]
    row = {
        "case_id": request["case_id"],
        "unallocated_budget_usd": f"{balance // 100}.{balance % 100:02}",
        "rationale": result["rationale"],
    }
    for column in HEADER:
        if column.endswith("_json"):
            row[column] = json.dumps(
                result[column[:-5]], ensure_ascii=False, separators=(",", ":"), allow_nan=False
            )
    return row


def run(batch, output, planner=plan, workers=1, traces=None):
    catalog = Catalog()
    failures = []

    def process(request):
        start = time.monotonic()
        row, failed = evaluate(request)
        if traces:
            save(
                traces / "runner" / (request["case_id"] + ".json"),
                {"seconds": time.monotonic() - start, "fallback": failed},
            )
        return row, failed

    def evaluate(request):
        try:
            return serialize(request, planner(catalog.packet(request))), False
        except Exception as exc:  # noqa: BLE001 - isolate each request in the batch
            diagnostic = f"Fallback for {request['case_id']} ({type(exc).__name__}). Full budget held."
            print(diagnostic, file=sys.stderr)
            row = serialize(
                request,
                {
                    "unallocated_cents": cents(request["budget_usd"]),
                    "allocations": [],
                    "decision_metrics": [],
                    "creative_recommendations": [],
                    "comparisons": [],
                    "evidence_refs": [],
                    "rationale": diagnostic,
                },
            )
            return row, True

    with open(output, "w", newline="", encoding="utf-8") as stream, ThreadPoolExecutor(workers) as pool:
        writer = csv.DictWriter(stream, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for row, failed in pool.map(process, batch):
            if failed:
                failures.append(row["case_id"])
            writer.writerow(row)
    return failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    subset = parser.add_mutually_exclusive_group()
    subset.add_argument("--samples", action="store_true")
    subset.add_argument("--pilot", action="store_true")
    parser.add_argument("--workers", type=int, default=48)
    parser.add_argument("--output", type=Path, default=ROOT / "output.csv")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--models", default=",".join(PRODUCTION), help="Comma-separated provider priority")
    mode.add_argument("--baseline", action="store_true", help="Use deterministic builder only")
    parser.add_argument(
        "--skip-gemini-primary", action="store_true", help="Only reuse cached Gemini 3.5 responses"
    )
    parser.add_argument("--offline", action="store_true", help="Use only cached model calls")
    parser.add_argument("--traces", type=Path)
    args = parser.parse_args()
    folder = None
    planner = plan
    if not args.baseline:
        from functools import partial

        from planner import Planner
        from writer import Writer

        client = Client(args.models.split(","), offline=args.offline)
        if args.offline and not (args.samples or args.pilot) and REPLAY.is_dir():
            client.load_replay()
        if args.skip_gemini_primary:
            from providers import GEMINI

            client.daily_exhausted.add(GEMINI)
        folder = args.traces or (
            WORK / "replayed" if client.responses is not None else WORK / "runs" / args.models.replace("/", "_")
        )
        builder = Planner(client, folder / "planner")
        writer = Writer(client, folder / "writer")
        planner = partial(plan, builder=builder, writer=writer)
    if args.pilot:
        from pilot import batches

        batch = batches()[1]
    else:
        batch = requests(args.samples)
    failures = run(batch, args.output, planner, args.workers, folder)
    if not args.baseline:
        print(f"{len(builder.fallbacks)} planner fallbacks, {len(writer.fallbacks)} writer fallbacks")
    print(f"{len(batch)} cases, {len(failures)} runner fallbacks. {args.output}")
    if not args.baseline and client.responses is not None and (failures or builder.fallbacks or writer.fallbacks):
        sys.exit("Incomplete offline replay. Check dataset, recorded responses and FFmpeg version.")
