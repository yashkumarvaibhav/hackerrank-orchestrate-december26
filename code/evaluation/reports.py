"""Build evaluation and usage Markdown from preserved traces, without model calls."""

import json
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from evaluate import AXES, DATA, DEST, ROOT, flagged, prepare, verified_records
from evidence import Catalog, read_csv, requests
from providers import GEMINI, META, SPARK, REPLAY, save
from run_report import usage
from reconcile import reconciliation
from spec import current_limits
from writer import media

HERE = Path(__file__).resolve().parent
RATES = {
    META: ("Meta", 0.07, 0.35),
    SPARK: ("Meta", 0.10, 0.20),
    GEMINI: ("Google", 0.30, 2.50),
    "gemini-3.1-flash-lite": ("Google", 0.25, 1.50),
    "openai/gpt-oss-120b": ("Groq", 0.15, 0.60),
}


def load(mode, directory):
    path = ROOT / "output.csv" if mode == "scored" else DATA / "sample_output.csv"
    traces = REPLAY / "traces"
    return verified_records(prepare(mode, path, traces), traces, mode, directory / mode)


def ids(keys):
    return ", ".join(keys) or "none"


def clean(s):
    return " ".join(s.split()).replace("|", r"\|").replace("<", "&lt;").replace(">", "&gt;")


def booking_note(e, row):
    limits = {(v["ad_id"], v["scope_id"]): v for v in (e.limits[k] for k in current_limits(e))}
    parts = [f"Budget USD {e.request['budget_usd']}, held {row['unallocated_budget_usd']}."]
    for a in json.loads(row["allocations_json"]):
        ad, sid = a["ad_variant_id"], a["scope"]["scope_id"]
        desc = f"{ad} / {sid} gets {a['allocation_usd']:g}"
        cap = e.scopes[sid]["max_spend_usd"]
        if cap is not None:
            desc += f" (scope cap {cap:g})"
        limit = limits.get((ad, sid))
        if limit and limit["max_spend_usd"] is not None:
            desc += f" ({limit['limit_id']} cap {limit['max_spend_usd']:g})"
        parts.append(desc + ".")
    return " ".join(parts)


def review_family(record):
    if record["judge"] is None:
        return "not judged"
    return "same-family (Meta)" if record.get("same_family") else "cross-family (Gemini)"


def results_report(gold, scored):
    pending = [k for k, t in scored.items() if t["judge"] is None]
    reviewed = {k: t for k, t in scored.items() if t["judge"]}
    groups = [("Worked samples", gold), ("Scored with judge", reviewed)]
    flags = [{k for k, t in rows.items() if flagged(t)} for _, rows in groups]
    gold_flags = [k for k, t in gold.items() if any(v.startswith("FLAG") for v in t["judge"].values())]
    judge_flags = [k for k, t in reviewed.items() if any(v.startswith("FLAG") for v in t["judge"].values())]
    rule_flags = [k for k, t in scored.items() if any(t["checks"].values())]
    lines = [
        "# Campaign evaluation",
        "",
        f"Evaluated CSV SHA-256 `{sha256((ROOT / 'output.csv').read_bytes()).hexdigest()}`.",
        "",
        f"Deterministic checks cover {len(scored)} cases. Model reviews covered {len(reviewed)} cases. "
        f"{len(pending)} cases were not judged within the time limit. "
        "The totals below exclude pending cases. CHECKS ONLY means a deterministic verdict with no judge response."
        if pending else f"All {len(scored)} cases have deterministic checks and model reviews.",
        "",
        "## Method",
        "",
        "The evaluator reads the frozen CSV and checks exact coverage, header, JSON, budget, current caps, scope and ad eligibility, cutoff, visible and explicitly requested citations, and numeric references. It replays the saved plan against the cutoff catalog and independently recomputes placement metrics from source counts, including whole bookings, net contribution, portfolio forecasts and pending audit bounds. Worked answers use deterministic sample selections and the media index. Scored answers use the frozen planner and inspection traces.",
        "",
        "Each judge reviews the request, brief, answer, records, limits, assignments and media observations. It checks claims in both the rationale and evidence details, including unsupported rules or thresholds. Gemini 3.5 Flash-Lite with 3.1 fallback provided 440 cross-family reviews, including 138 verified reviews of unchanged Ember answers and 302 new reviews of Spark answers. After both daily quotas ran out, two workers sent the other 60 Spark answers to Ember with retries and a 30-minute cutoff. Those reviews are same-family (Meta). Spark and Ember can share errors. The 37 worked examples calibrate Gemini only. The reviewer has no tool for changing any allocation. It judges citation support, coverage of every requested part and consistency of the decision. Any deterministic violation or any FLAG produces one overall FLAG. Reasons below are model judgments and may be wrong. A PASS cannot establish scored accuracy. The evaluator verifies inspection response text, source digests, call budget and exported citations against the case traces. The judge reads the observations and does not view the raw media.",
        "",
        "## Calibration and totals",
        "",
        "| Set | Cases | Deterministic flags | Judge evidence flags | Judge reasoning flags | Judge decision flags | PASS | FLAG |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for (name, group), f in zip(groups, flags):
        n = len(group)
        counts = [sum(t["judge"][a].startswith("FLAG") for t in group.values()) for a in AXES]
        lines.append(
            f"| {name} | {n} | {sum(any(t['checks'].values()) for t in group.values())} | "
            f"{counts[0]} | {counts[1]} | {counts[2]} | {n - len(f)} | {len(f)} |"
        )
    lines += [
        "",
        f"Assuming the worked answers are correct, Gemini flagged {len(gold_flags)}/{len(gold)} "
        f"({len(gold_flags)/len(gold):.2%}) in calibration. This counts judge flags alone. "
        "The PASS and FLAG columns combine deterministic and model findings. "
        "Calibration cannot measure missed errors or establish scored accuracy.",
        "",
        "### Worked sample findings",
        "",
    ]
    for k, t in gold.items():
        if flagged(t):
            reasons = [f"Check — {clean(issue)}" for issues in t["checks"].values() for issue in issues]
            reasons.extend(f"{a.title()} — {clean(v)}" for a, v in t["judge"].items() if v.startswith("FLAG"))
            lines.append(f"- {k} ({t['judge_model']}) " + " ".join(reasons))
    lines += [
        "",
        "## Judge coverage",
        "",
    ]
    for family in ("cross-family (Gemini)", "same-family (Meta)"):
        subset = [t for t in reviewed.values() if review_family(t) == family]
        count = sum(map(flagged, subset))
        lines.append(f"- Scored {family} — {len(subset)} reviews, {len(subset)-count} PASS, {count} FLAG.")
    for name, group in groups:
        counts = Counter(
            (
                t["judge_model"],
                any(x.startswith("FLAG") for x in t["judge"].values()),
            )
            for t in group.values()
        )
        for model in sorted({k[0] for k in counts}):
            total = counts[model, True] + counts[model, False]
            lines.append(
                f"- {name}, {model} — {counts[model, True]} {'flag' if counts[model, True] == 1 else 'flags'} in {total} {'verdict' if total == 1 else 'verdicts'}."
            )
    lines += [
        "",
        "Different request mixes prevent a direct comparison of flag rates.",
        "",
        "## Scored verdicts",
        "",
        f"Flagged cases were {ids(k for k in scored if k in flags[1])}.",
        "",
        f"The judge flagged {len(judge_flags)} cases. Deterministic checks found {len(rule_flags)} mismatches ({ids(rule_flags)}). These checks cannot interpret every possible phrasing. Cases flagged only by deterministic checks were {ids(k for k in rule_flags if k not in judge_flags)}.",
        "",
        "Each case occurs once. Evidence, reasoning and decision are raw judge assessments. Checks include actual bookings and active dollar ceilings on flagged cases. Only allocation_usd draws down the request budget. Historical spend_usd is evidence for the decision. A booking equal to a cap is allowed.",
        "",
        "| Case | Verdict | Checks | Final writer | Judge | Review | Evidence | Reasoning | Decision |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    catalog = Catalog()
    batch = {x["case_id"]: x for x in requests()}
    rows = {x["case_id"]: x for x in read_csv(ROOT / "output.csv")}
    index = lines.index("## Scored verdicts")
    lines[index:index] = reconciliation(scored, rows, batch, catalog, sha256((ROOT / "output.csv").read_bytes()).hexdigest())
    for k, t in scored.items():
        model = t["judge_model"]
        findings = (
            "FLAG " + clean(", ".join(x for vs in t["checks"].values() for x in vs))
            if any(t["checks"].values())
            else "PASS"
        )
        if t["judge"] is None:
            note = booking_note(catalog.packet(batch[k]), rows[k])
            lines.append(f"| {k} | {findings} (CHECKS ONLY) | {note} | {t['writer']} | — | not judged | — | — | — |")
            continue
        if flagged(t):
            findings += ". " + booking_note(catalog.packet(batch[k]), rows[k])
        lines.append(
            f"| {k} | {'FLAG' if flagged(t) else 'PASS'} | {findings} | {t['writer']} | {model} | {review_family(t)} | "
            + " | ".join(clean(t["judge"][a]) for a in AXES)
            + " |"
        )
    return "\n".join(lines) + "\n"


def cost(model, u):
    _, inp, out = RATES[model]
    return (inp * u["prompt_tokens"] + out * u["completion_tokens"]) / 1_000_000


def flag_report(scored):
    lines = ["# Scored cases flagged for review", "",
             "Each entry shows the exported rationale, the booking checked against the request, "
             "and the original reasons for every flagged axis. The reasons can be wrong. "
             "Historical delivery spend is separate from the new allocation. No answers were edited.", ""]
    rows = {r["case_id"]: r for r in read_csv(ROOT / "output.csv")}
    batch = {r["case_id"]: r for r in requests()}
    catalog = Catalog()
    for family in ("cross-family (Gemini)", "same-family (Meta)"):
        links = [f"[{k}](#{k})" for k, t in scored.items() if review_family(t) == family and flagged(t)]
        lines.extend([f"**{family} · {len(links)} flagged**", "", ", ".join(links) or "None.", ""])
    pending = [k for k, t in scored.items() if t["judge"] is None]
    if pending:
        lines.extend([f"**{len(pending)} not judged** — {ids(pending)}.", ""])
    for key, record in scored.items():
        if record["judge"] and flagged(record):
            lines.extend([f"## {key}", "", f"Final writer `{record['writer']}` · Judge `{record['judge_model']}` · {review_family(record)}", ""])
            lines.extend(["> " + clean(rows[key]["rationale"]), "",
                          "**Booking check** " + booking_note(catalog.packet(batch[key]), rows[key]), ""])
            for axis in AXES:
                reason = record["judge"][axis]
                if reason.startswith("FLAG "):
                    lines.append(f"- **{axis.title()}** {clean(reason[5:])}")
                lines.extend(f"- **Check** {clean(issue)}" for issue in record["checks"][axis])
            lines.append("")
    return "\n".join(lines)


def usage_report(gold, scored, traces):
    generation = ["intent", "intent scope", "creative review", "inspection", "planner", "writer"]
    stats = defaultdict(Counter)
    live = defaultdict(Counter)

    def add(stage, calls):
        for c in calls:
            key = (stage, c["model"])
            stats[key].update(usage(c))
            if c.get("cached") is False:
                live[key].update(usage(c))

    for key, t in scored.items():
        for stage in ["planner", "writer"]:
            for call in json.loads((traces / stage / (key + ".json")).read_text())["calls"]:
                add(call.get("stage", stage), [call])
        add("judge", t["calls"])
    for t in gold.values():
        add("worked calibration", t["calls"])
    for x in media()["assets"].values():
        add("media", [dict(c, model=x["model"]) for c in x["calls"]])
    review_note = ("Judge usage is separate and included in the combined total."
                   if any(s == "judge" for s, _ in stats)
                   else "Only deterministic checks ran. No judge calls are included.")
    pending = sum(t.get("judge") is None for t in scored.values())
    if pending and gold:
        review_note += f" Models completed {len(scored)-pending} reviews. {pending} cases were not judged."
    lines = [
        "# Model usage and cost",
        "",
        f"The final 500-request CSV has SHA-256 `{sha256((ROOT / 'output.csv').read_bytes()).hexdigest()}`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. {review_note} All per-request averages use 500 requests.",
        "",
        "## Scored workload",
        "",
        "Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports in the recorded response chains. The judge totals count each of the 440 cross-family Gemini reviews once. Muse Ember 1.1 judge calls cover only Spark answers and are same-family (Meta). Spark responses include rejected attempts and repairs. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.",
        "",
        "| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    def line(stage, m):
        u = stats[stage, m]
        return (
            f"| {stage} | {RATES[m][0]} | {m} | {u['responses']} | {u['cache']} | {u['attempts']} | "
            f"{u['errors']} | {u['prompt_tokens']:,} | {u['completion_tokens']:,} | {u['total_tokens']:,} | {cost(m, u):.6f} |"
        )

    for stage in generation + ["judge", "media"]:
        lines.extend(line(stage, m) for s, m in sorted(stats) if s == stage)
    lines += [
        "",
        "| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for label, stages, data in [
        ("Generation", generation, stats),
        ("Judge", ["judge"], stats),
        ("Generation and judge", generation + ["judge"], stats),
        ("Live generation only", generation, live),
        ("Live generation and judge", generation + ["judge"], live),
        ("Including one full media index", generation + ["judge", "media"], stats),
    ]:
        keys = [k for k in data if k[0] in stages]
        u = sum((data[k] for k in keys), Counter())
        dollars = sum(cost(k[1], data[k]) for k in keys)
        lines.append(
            f"| {label} | {u['responses']} | {u['attempts']} | {u['prompt_tokens']:,} | "
            f"{u['completion_tokens']:,} | {u['total_tokens']:,} | {u['total_tokens'] / 500:,.2f} | "
            f"{dollars:.6f} | {dollars / 500:.8f} |"
        )
    lines += [
        "",
        "## Indexing and sample calibration",
        "",
        "The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. Sample calibration calls are excluded from the 500-request totals, as are earlier development pilots, superseded Gemini short drafts and their abandoned Meta reviews, sample generation and offline verification.",
        "",
        *(lines[8:10] if gold else []),
    ]
    for s, m in sorted(stats):
        if s not in generation + ["judge", "media"]:
            lines.append(line(s, m))
    lines += [
        "",
        "## Price basis",
        "",
        "- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.",
        "- [Meta Contributor pricing](https://dev.meta.ai/docs/pricing-rate-limits) lists Muse Spark 1.3 Contributor at $0.10 input and $0.20 output per million tokens. The estimate treats input as uncached.",
        "- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.",
        "- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens. Provider probes and superseded runs are excluded.",
        "",
        "Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.",
    ]
    return "\n".join(lines) + "\n"


def deterministic_reports(traces):
    """Publish only checks computed from this export, without carrying forward judge answers."""
    path = ROOT / "output.csv"
    rows = {row["case_id"]: row for row in read_csv(path)}
    lines = [
        "# Scored deterministic evaluation", "",
        f"CSV SHA-256 `{sha256(path.read_bytes()).hexdigest()}`.", "",
        "Judge pending. PASS means the automated checks passed. These checks cover visible sources, "
        "tool provenance, selected metrics, proposal structure and timing, approval decisions and budget replay. "
        "They cannot establish the accuracy of visual interpretations or every claim in the rationale.", "",
        "| Case | Verdict | Cited records | Funded placements | Balance USD | Reason |",
        "|---|---|---:|---:|---:|---|",
    ]
    scored = {}
    catalog = Catalog()
    batch = {r["case_id"]: r for r in requests()}
    for key, checks, _ in prepare("scored", path, traces):
        scored[key] = {"calls": []}
        errors = [f"{axis} {issue}" for axis, issues in checks.items() for issue in issues]
        row = rows[key]
        reason = clean(", ".join(errors)) if errors else clean(
            "Verified " + booking_note(catalog.packet(batch[key]), row)
        )
        lines.append(f"| {key} | {'FLAG' if errors else 'PASS'} | {len(json.loads(row['evidence_refs_json']))} "
                     f"| {len(json.loads(row['allocations_json']))} | {row['unallocated_budget_usd']} | {reason} |")
    (HERE / "evaluation.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "usage_report.md").write_text(usage_report({}, scored, traces), encoding="utf-8")


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--deterministic"]:
        deterministic_reports(REPLAY / "traces")
        sys.exit()
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--publish", action="store_true", help="Bundle verified live reviews for offline use")
    args = parser.parse_args()
    bundle = REPLAY / "verdicts"
    gold, scored = [load(mode, DEST if args.publish else bundle) for mode in ("gold", "scored")]
    if args.publish:
        for mode, records in [("gold", gold), ("scored", scored)]:
            for key, record in records.items():
                save(bundle / mode / (key + ".json"), record)
    (HERE / "evaluation.md").write_text(results_report(gold, scored), encoding="utf-8")
    (HERE / "flags.md").write_text(flag_report(scored), encoding="utf-8")
    (HERE / "usage_report.md").write_text(usage_report(gold, scored, REPLAY / "traces"), encoding="utf-8")
