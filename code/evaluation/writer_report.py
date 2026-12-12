"""Re-audit exported CSV text against reconstructed facts and the two stage traces."""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from contract import validate
from evidence import Catalog, requests
from pilot import batches
from solver import solve
from spec import DecisionSpec
from writer import NumericAudit, narrative, packet


def stage_stats(traces):
    calls = [call for trace in traces for call in trace["calls"]]
    usage = [call["usage"] for call in calls if "usage" in call]
    return dict(
        responses=len(usage),
        models=dict(Counter(c["model"] for c in calls if "usage" in c)),
        repairs=sum(t["repair_retries"] for t in traces),
        fallbacks=sum(t["fallback"] for t in traces),
        **{
            k: sum(u.get(k, 0) for u in usage) for k in ("prompt_tokens", "completion_tokens", "total_tokens")
        },
    )


def audit(batch, path, traces):
    rows = validate(path, batch)
    catalog = Catalog()
    stages = {"planner": [], "writer": []}
    failures = {}
    for request in batch:
        key = request["case_id"]
        for stage, items in stages.items():
            items.append(json.loads((traces / stage / (key + ".json")).read_text(encoding="utf-8")))
        e = catalog.packet(request)
        spec = DecisionSpec.parse(stages["planner"][-1]["final_spec"], e)
        facts = packet(e, spec, solve(e, spec))
        unmatched = NumericAudit(facts).unmatched(narrative(rows[key]))
        if unmatched:
            failures[key] = unmatched
    creative = {k for k, v in rows.items() if v["creative_recommendations"]}
    comparisons = {k for k, v in rows.items() if v["comparisons"]}
    return dict(
        rows=len(rows),
        creative=len(creative),
        comparisons=len(comparisons),
        either=len(creative | comparisons),
        both=len(creative & comparisons),
        entries=dict(Counter(x["status"] for r in rows.values() for x in r["comparisons"])),
        unmatched=failures,
        **{k: stage_stats(t) for k, t in stages.items()},
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("subset", choices=("samples", "pilot", "scored"))
    parser.add_argument("csv", type=Path)
    parser.add_argument("traces", type=Path)
    args = parser.parse_args()
    batch = requests() if args.subset == "scored" else batches()[int(args.subset == "pilot")]
    report = audit(batch, args.csv, args.traces)
    print(json.dumps(report, indent=2))
    raise SystemExit(bool(report["unmatched"]))
