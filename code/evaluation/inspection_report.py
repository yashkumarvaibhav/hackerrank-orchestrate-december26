"""Compare scored exports and refresh the evidence ledger from validated case traces."""

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from change_report import brief

from contract import parse_row
from evaluation.run_report import TRACES
from evidence import ROOT, Catalog, read_csv, requests
from inspection import audit_tools
from solver import solve
from spec import DecisionSpec
from writer import conditional_test, contradiction, named_sources


def clean(s):
    return " ".join(s.split()).replace("|", r"\|").replace("<", "&lt;").replace(">", "&gt;")


def compare(before, prior):
    export = ROOT / "output.csv"
    old, new = ({x["case_id"]: x for x in read_csv(path)} for path in (before, export))
    batch = requests()
    assert set(old) == set(new) == {x["case_id"] for x in batch}
    catalog = Catalog()
    stats = Counter()
    audit, decisions, other, tools = [], [], [], []
    for r in batch:
        key = r["case_id"]
        path = Path("planner") / (key + ".json")
        trace = json.loads((TRACES / path).read_text())
        previous = json.loads((prior / path).read_text())
        e = catalog.packet(r)
        spec = DecisionSpec.parse(trace["final_spec"], e)
        row = parse_row(new[key])
        audit_tools(e, spec, trace, row["evidence_refs"])
        assert not contradiction(row["rationale"], row["allocations"], float(row["unallocated_budget_usd"]))
        assert set(named_sources(e)) <= {x["source_id"] for x in row["evidence_refs"]}
        stats["named"] += bool(named_sources(e))
        condition = conditional_test(spec.intent.conditional, solve(e, spec)["decision_metrics"])
        if condition:
            ad, settled = condition
            assert any(x["status"] == "proposed" for x in row["comparisons"]) == settled
            assert not settled or any(x["ad_variant_id"] == ad for x in row["creative_recommendations"])
            stats["settled_zero" if settled else "pending"] += 1
        for stage in ("planner", "writer", "runner"):
            stats[stage + "_fallback"] += json.loads((TRACES / stage / path.name).read_text())["fallback"]
        fields = [k.removesuffix("_json") for k in new[key] if old[key][k] != new[key][k]]
        stats.update(fields)
        stats["changed_rows"] += bool(fields)
        evidence = []
        if spec.reviews:
            stats["reviewed"] += 1
            for x in spec.reviews.ads:
                audit.append(f"| {key} | {x.ad_id} | {x.decision} | {x.field} | {clean(x.quote)} |")
        for event in trace.get("tools", []):
            stats[event["tool"]] += 1
            if event["tool"] == "inspect_media":
                a = event["arguments"]
                labels = ", ".join(event["aliases"])
                if event.get("frames_ms"):
                    stats["video"] += 1
                    labels += f" [{a['start_ms']},{a['end_ms']}) ms"
                answer = clean(event["answer"])
                evidence.append(f"{labels} — {answer}")
                tools.append(f"| {key} | {labels} | {clean(a['question'])} | {answer} |")
        stats["inspected"] += bool(evidence)
        if spec.slots:
            evidence.extend(f"{s.source_id} — {s.quote}" for s in spec.slots)

        def status(t):
            return {x["ad_id"]: x["decision"] for x in (t["final_spec"]["reviews"] or {"ads": []})["ads"]}

        changes = [
            f"{ad} {status(previous).get(ad)} → {v}"
            for ad, v in status(trace).items()
            if status(previous).get(ad) != v
        ]
        if changes:
            stats["approval_changes"] += 1
        if spec.slots:
            changes.append("Signed test unchanged" if not fields else "Signed test recalculated")
        previous_creative = json.loads(old[key]["creative_recommendations_json"])
        creative = row["creative_recommendations"]
        if bool(previous_creative) != bool(creative):
            stats["creative_added" if creative else "creative_lost"] += 1
            changes.append(
                "Added creative — " + clean(creative[0]["element"]) if creative else "Removed creative"
            )
        if "allocations" in fields or changes:
            decisions.append(
                f"| {key} | {brief(old[key])} | {brief(new[key])} | {new[key]['unallocated_budget_usd']} | "
                f"{', '.join(changes) or 'Unchanged'} | {'<br>'.join(evidence)} |"
            )
        if fields:
            other.append(f"| {key} | {', '.join(fields)} |")
    print(stats)
    docs = ROOT / "code/docs"
    (docs / "creative-audit.md").write_text(
        "\n".join(
            [
                "# Candidate creative review",
                "",
                "Reviewed excerpts from the final planner traces. An approval still requires eligible scope, passing metrics and available capacity before funding.",
                "",
                "| Case | Ad | Meets creative rule | Field | Verified excerpt |",
                "|---|---|---|---|---|",
                *audit,
                "",
                "## Visual tool calls",
                "",
                "One row per call. Shared assets list their aliases. Video intervals use original milliseconds. Visual estimates, OCR and judgments may be inaccurate.",
                "",
                "| Case | Asset | Question | Ember answer |",
                "|---|---|---|---|",
                *tools,
                "",
            ]
        ),
        encoding="utf-8",
    )
    (docs / "native-frame-diff.md").write_text(
        "\n".join(
            [
                "# Native frame and creative coverage comparison",
                "",
                f"Prior CSV `{hashlib.sha256(before.read_bytes()).hexdigest()}` · final CSV `{hashlib.sha256(export.read_bytes()).hexdigest()}`.",
                "",
                f"{len(batch)} cases. {stats['changed_rows']} changed rows, {stats['allocations']} allocation changes, {stats['unallocated_budget_usd']} balance changes and {stats['decision_metrics']} changed metric arrays. {stats['approval_changes']} cases changed a creative clearance. {stats['creative_added']} rows gained a creative recommendation and {stats['creative_lost']} lost one. [Full inspection ledger](creative-audit.md#visual-tool-calls).",
                "",
                "## Changed allocations, clearances, creative coverage and signed tests",
                "",
                "Amounts in USD. Signed tests use active limit records. The visual answers are quoted from the tool traces.",
                "",
                "| Case | Before | After | Held after | Review or test | Evidence |",
                "|---|---|---|---:|---|---|",
                *decisions,
                "",
                "## All changed rows",
                "",
                "| Case | Changed columns |",
                "|---|---|",
                *other,
                "",
            ]
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("before", type=Path)
    parser.add_argument("prior", type=Path)
    args = parser.parse_args()
    compare(args.before, args.prior)
