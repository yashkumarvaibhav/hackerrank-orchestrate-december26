"""Compare two API exports and replay the new routing with only creative exclusions disabled."""

import argparse
import hashlib
import json
import sys
from collections import Counter
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contract import HEADER
from evaluation.run_report import TRACES
from evidence import ROOT, Catalog, read_csv, requests
from providers import PRODUCTION, Client
from solver import solve
from spec import DecisionSpec
from writer import FORMAT, messages, packet


def brief(row):
    return (
        ", ".join(
            f"{a['ad_variant_id']} {a['allocation_usd']:g}" for a in json.loads(row["allocations_json"])
        )
        or "None"
    )


def compare(before, old_traces):
    old, new = ({x["case_id"]: x for x in read_csv(path)} for path in (before, ROOT / "output.csv"))
    batch = requests()
    assert set(old) == set(new) == {r["case_id"] for r in batch}
    totals = Counter()
    catalog = Catalog()
    client = Client(PRODUCTION, offline=True)
    allocation = []
    other = []
    reviewed = []
    for req in batch:
        key = req["case_id"]
        e = catalog.packet(req)

        def trace(folder, stage, key=key):
            return json.loads((folder / stage / (key + ".json")).read_text())

        before_spec = trace(old_traces, "planner")["final_spec"]
        current = trace(TRACES, "planner")["final_spec"]
        spec = DecisionSpec.parse(current, e)
        assert spec.intent and {k: current[k] for k in before_spec} == before_spec, key
        control = replace(
            spec, intent=replace(spec.intent, requirement=None), reviews=None, proposal_quote=None
        )
        replay = solve(e, control)
        for name in ["allocations", "decision_metrics"]:
            assert (
                json.dumps(replay[name], ensure_ascii=False, separators=(",", ":"))
                == old[key][name + "_json"]
            ), key
        assert f"{replay['unallocated_cents'] / 100:.2f}" == old[key]["unallocated_budget_usd"], key
        calls = []
        client.complete(messages(packet(e, control, replay)), FORMAT, calls)
        assert calls[0]["cache_key"] == trace(old_traces, "writer")["calls"][0]["cache_key"], key
        fields = [k for k in HEADER if new[key][k] != old[key][k]]
        totals.update(fields)
        if spec.reviews:
            for x in spec.reviews.ads:
                quote = " ".join(x.quote.split()).replace("|", r"\|")
                reviewed.append(f"| {key} | {x.ad_id} | {x.decision} | {x.field} | {quote} |")
        if not fields:
            continue
        if "allocations_json" in fields:
            blocked = spec.blocked_placements(e)
            assert any(
                (a["ad_variant_id"], a["scope"]["scope_id"]) in blocked
                for a in json.loads(old[key]["allocations_json"])
            ), key
            requirement = spec.intent.requirement
            source = e.limits.get(requirement.source_id, {}).get("reason", requirement.quote)
            reason = " ".join(source.split()).replace("|", r"\|")
            allocation.append(
                f"| {key} | {brief(old[key])} | {brief(new[key])} | {new[key]['unallocated_budget_usd']} | {reason} |"
            )
        else:
            errors = trace(TRACES, "writer")["validation_errors"]
            why = (
                "requested comparison"
                if spec.proposal_quote
                else "partial commitment"
                if any("Only commit" in x for x in errors)
                else "review"
            )
            other.append(f"| {key} | {why} | {', '.join(x.removesuffix('_json') for x in fields)} |")
    print(totals, len(allocation), len(other), len(reviewed))
    docs = ROOT / "code/docs"
    (docs / "allocation-diff.md").write_text(
        "\n".join(
            [
                "# Scored output comparison",
                "",
                f"Baseline `{hashlib.sha256(before.read_bytes()).hexdigest()}`. New export `{hashlib.sha256((ROOT / 'output.csv').read_bytes()).hexdigest()}`.",
                "",
                f"{len(batch)} rows checked. {len(allocation)} changed allocation, {len(other)} changed only answer fields and {len(batch) - len(allocation) - len(other)} stayed identical. {totals['unallocated_budget_usd']} balances and {totals['decision_metrics_json']} metric arrays changed.",
                "",
                "In the control replay with creative exclusions disabled, every prior economic plan field, allocation, balance, metric array and first writer request hash matched. Each allocation change removes a previously funded placement excluded by the new review. See the [verified creative quotes](creative-audit.md) for individual candidates.",
                "",
                "## Allocation changes in USD",
                "",
                "| Case | Before | After | Held after | Quoted requirement |",
                "|---|---|---|---:|---|",
                *allocation,
                "",
                "## Other changes",
                "",
                "| Case | Reason | Changed columns |",
                "|---|---|---|",
                *other,
                "",
            ]
        ),
        encoding="utf-8",
    )
    (docs / "creative-audit.md").write_text(
        "\n".join(
            [
                "# Candidate creative review",
                "",
                "Each decision applies to the cited requirement's placement. Whitespace in excerpts is normalized for display. A pass still requires eligible scope, metric clearance and available capacity. A verified quote establishes provenance. Interpreting its meaning remains a model judgment.",
                "",
                "| Case | Ad | Meets creative rule | Field | Verified excerpt |",
                "|---|---|---|---|---|",
                *reviewed,
                "",
            ]
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("before", type=Path)
    parser.add_argument("old_traces", type=Path)
    args = parser.parse_args()
    compare(args.before, args.old_traces)
