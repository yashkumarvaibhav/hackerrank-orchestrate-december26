"""Summarize validated CSV rows and original run traces by exploration family."""

import json
import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from contract import validate
from evidence import ROOT, requests
from providers import META, PRODUCTION, WORK

TRACES = WORK / "runs" / ",".join(PRODUCTION).replace("/", "_")


def families(path, keys):
    table = path.read_text(encoding="utf-8").split("| Main task |", 1)[1].split("\n\n", 1)[0]
    groups = {}
    for line in table.splitlines()[2:]:
        name, count, _, ids = [s.strip() for s in line.strip("|").split("|")]
        groups[name] = ["case_" + x.strip() for x in ids.split(",")]
        if int(count) != len(groups[name]):
            raise ValueError(f"Family count mismatch for {name}")
    if Counter(k for group in groups.values() for k in group) != Counter(list(keys)):
        raise ValueError("Family table must partition all requests exactly once")
    return groups


def usage(call):
    result = Counter(
        responses=int("usage" in call),
        cache=int(call.get("cached", False)),
        attempts=int(call.get("cached") is False),
        errors=int("error" in call),
    )
    result.update(call.get("usage", {}))
    return result


def report(rows, traces):
    groups = families(ROOT / "code/docs/exploration.md", rows.keys())
    starts = []
    totals = {}
    for family, keys in [("All", list(rows)), *groups.items()]:
        counts = Counter(rows=len(keys))
        stages = defaultdict(Counter)
        live = defaultdict(Counter)
        for key in keys:
            row = rows[key]
            counts["held"] += not row["allocations"]
            counts["creative"] += bool(row["creative_recommendations"])
            counts["comparisons"] += bool(row["comparisons"])
            for stage in ("planner", "writer", "runner"):
                path = traces / stage / (key + ".json")
                trace = json.loads(path.read_text(encoding="utf-8"))
                counts[stage + "_fallbacks"] += trace["fallback"]
                if stage == "runner":
                    counts["case_seconds"] += trace["seconds"]
                    continue
                counts[stage + "_repairs"] += trace["repair_retries"]
                for call in trace["calls"]:
                    name = stage + "/" + call["model"]
                    stages[name].update(usage(call))
                    if call.get("cached") is False:
                        live[name].update(usage(call))
                        if family == "All" and call["model"] == META:
                            starts.append(call["started_at"])
        counts["case_seconds"] = round(counts["case_seconds"], 2)
        totals[family] = {"counts": counts, "stages": stages, "live": live}
    starts.sort()
    peak = max((i + 1 - bisect_right(starts, t - 60) for i, t in enumerate(starts)), default=0)
    return {"peak_ember_per_minute": peak, "families": totals}


def markdown(data):
    print(
        "| Family | Valid | Held | Comparisons | Creative | P repairs / fallback | W repairs / fallback | Runner fallback | Case s |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for family, item in data["families"].items():
        c = item["counts"]
        print(
            f"| {family} | {c['rows']} | {c['held']} | {c['comparisons']} | {c['creative']} | "
            f"{c['planner_repairs']} / {c['planner_fallbacks']} | "
            f"{c['writer_repairs']} / {c['writer_fallbacks']} | {c['runner_fallbacks']} | "
            f"{c['case_seconds']:,.2f} |"
        )
    print(
        "\n| Family | Stage / model | Responses | Cached | Live attempts | Errors | Input | Output | Total | Live input | Live output |"
    )
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for family, item in data["families"].items():
        for name, u in sorted(item["stages"].items()):
            v = item["live"].get(name, Counter())
            print(
                f"| {family} | {name} | {u['responses']} | {u['cache']} | {u['attempts']} | {u['errors']} | "
                f"{u['prompt_tokens']:,} | {u['completion_tokens']:,} | {u['total_tokens']:,} | "
                f"{v['prompt_tokens']:,} | {v['completion_tokens']:,} |"
            )


if __name__ == "__main__":
    data = report(validate(ROOT / "output.csv", requests()), TRACES)
    if "--markdown" in sys.argv:
        markdown(data)
    else:
        print(json.dumps(data, indent=2))
