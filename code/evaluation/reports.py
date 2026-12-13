"""Build evaluation and usage Markdown from preserved traces, without model calls."""

import json
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from evaluate import AXES, DATA, DEST, ROOT, TRACES, WORK, prepare
from evidence import Catalog, read_csv, requests
from providers import GEMINI, META, REPLAY, compact
from run_report import usage
from spec import current_limits
from writer import media

HERE = Path(__file__).resolve().parent
RATES = {
    META: ("Meta", 0.07, 0.35),
    GEMINI: ("Google", 0.30, 2.50),
    "gemini-3.1-flash-lite": ("Google", 0.25, 1.50),
    "openai/gpt-oss-120b": ("Groq", 0.15, 0.60),
}


def load(mode):
    path = {
        "scored": ROOT / "output.csv",
        "gold": DATA / "sample_output.csv",
        "samples": WORK / "p7/samples.csv",
    }[mode]
    traces = TRACES if mode == "scored" else WORK / "p7/samples"
    results = {}
    for key, checks, messages in prepare(mode, path, traces):
        trace = json.loads((DEST / mode / (key + ".json")).read_text())
        if trace["signature"] != sha256(compact(messages).encode()).hexdigest() or checks != trace["checks"]:
            raise ValueError(f"stale {mode} trace for {key}")
        if (
            not trace["judge"]
            or sum("usage" in x and not x.get("invalid_verdict") for x in trace["calls"]) != 1
        ):
            raise ValueError(f"missing unique judge answer for {mode} {key}")
        results[key] = trace
    return results


def flagged(t):
    return any(t["checks"].values()) or any(x.startswith("FLAG") for x in t["judge"].values())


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


def results_report(gold, samples, scored):
    groups = [("Worked samples", gold), ("Generated samples", samples), ("Scored", scored)]
    flags = [{k for k, t in rows.items() if flagged(t)} for _, rows in groups]
    judge_flags = [k for k, t in scored.items() if any(v.startswith("FLAG") for v in t["judge"].values())]
    rule_flags = [k for k, t in scored.items() if any(t["checks"].values())]
    diff = flags[0] ^ flags[1]
    changed = [
        k
        for k in gold
        if any(
            gold[k]["judge"][axis].startswith("FLAG") != samples[k]["judge"][axis].startswith("FLAG")
            for axis in AXES
        )
    ]
    lines = [
        "# Campaign evaluation",
        "",
        f"Evaluated CSV SHA-256 `{sha256((ROOT / 'output.csv').read_bytes()).hexdigest()}`.",
        "",
        "## Method",
        "",
        "The evaluator reads the frozen CSV and checks exact coverage, header, JSON, budget, current caps, scope and ad eligibility, cutoff, visible and explicitly requested citations, and numeric references. It replays the saved plan against the cutoff catalog and independently recomputes placement metrics from source counts, including whole bookings, net contribution, portfolio forecasts and pending audit bounds. The worked and generated samples use the same cutoff evidence and sample planner selections. The worked answer is never shown to the judge of a generated answer.",
        "",
        "Each answer then receives one structured model review of its request, answer, brief, linked records, visible limits, trial assignments and local media observations. Both configured Gemini judges reached daily quotas and the Groq probe returned HTTP 403. This evaluation uses separate Muse Ember 1.1 calls. Sharing a model with the writer can correlate errors. The reviewer has no tool for changing any allocation. It judges citation support, coverage of every requested part and consistency of the decision. Any deterministic violation or any FLAG produces one overall FLAG. Reasons below are model judgments and may be wrong. A PASS cannot establish scored accuracy. The evaluator verifies inspection response text, source digests, call budget and exported citations against the case traces. The judge reads the observations and does not view the raw media.",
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
        f"Treating worked answers as correct, the observed false-alarm rate is {len(flags[0])}/{len(gold)} ({len(flags[0]) / len(gold):.2%}). False alarms on worked answers were {ids(sorted(flags[0]))}.",
        "",
        f"Overall labels disagree on {len(diff)} pairs ({ids(sorted(diff))}). Cases with a different axis label were {ids(changed)}. Both versions were flagged on {ids(sorted(flags[0] & flags[1]))}. This paired comparison measures consistency and false alarms. It cannot estimate missed errors on unseen scored answers.",
        "",
        "### Sample flag reasons",
        "",
    ]
    for name, rows in groups[:2]:
        if not any(flagged(t) for t in rows.values()):
            lines.append(f"- {name} had no flags.")
        for k, t in rows.items():
            if flagged(t):
                lines.append(
                    f"- {name}, {k}. "
                    + " ".join(
                        f"**{a.title()}** {clean(v)}" for a, v in t["judge"].items() if v.startswith("FLAG")
                    )
                )
    lines += [
        "",
        "## Judge coverage",
        "",
    ]
    for name, group in groups:
        counts = Counter(
            (
                t["calls"][-1]["model"],
                any(x.startswith("FLAG") for x in t["judge"].values()),
            )
            for t in group.values()
        )
        for model in sorted({k[0] for k in counts}):
            total = counts[model, True] + counts[model, False]
            lines.append(
                f"- {name}, {model} — {counts[model, True]} flags in {total} {'verdict' if total == 1 else 'verdicts'}."
            )
    lines += [
        "",
        "The worked and generated sets can use different fallback models. Different request mixes prevent a direct comparison of flag rates.",
        "",
        "## Scored verdicts",
        "",
        f"Flagged cases were {ids(k for k in scored if k in flags[2])}.",
        "",
        f"The judge flagged {len(judge_flags)} cases. An additional deterministic check checks for unfunded opening recommendations, refusals to fund booked ads and commitments of held funds. It caught {len(rule_flags)} mismatches ({ids(rule_flags)}). It does not interpret every possible phrasing. Cases flagged only by deterministic checks were {ids(k for k in rule_flags if k not in judge_flags)}.",
        "",
        "Each case occurs once. Evidence, reasoning and decision are raw judge assessments. Checks include actual bookings and active dollar ceilings on flagged cases. Only allocation_usd draws down the request budget. Historical spend_usd is evidence for the decision. A booking equal to a cap is allowed. Some judge flags conflate these amounts, so consult the checks before acting on a budget objection.",
        "",
        "| Case | Verdict | Checks | Judge | Evidence | Reasoning | Decision |",
        "|---|---|---|---|---|---|---|",
    ]
    catalog = Catalog()
    batch = {x["case_id"]: x for x in requests()}
    rows = {x["case_id"]: x for x in read_csv(ROOT / "output.csv")}
    for k, t in scored.items():
        model = t["calls"][-1]["model"]
        findings = (
            "FLAG " + clean(", ".join(x for vs in t["checks"].values() for x in vs))
            if any(t["checks"].values())
            else "PASS"
        )
        if flagged(t):
            findings += ". " + booking_note(catalog.packet(batch[k]), rows[k])
        lines.append(
            f"| {k} | {'FLAG' if flagged(t) else 'PASS'} | {findings} | {model} | "
            + " | ".join(clean(t["judge"][a]) for a in AXES)
            + " |"
        )
    return "\n".join(lines) + "\n"


def cost(model, u):
    _, inp, out = RATES[model]
    return (inp * u["prompt_tokens"] + out * u["completion_tokens"]) / 1_000_000


def usage_report(gold, samples, scored, traces=TRACES):
    generation = ["intent", "intent scope", "creative review", "inspection", "planner", "writer"]
    stats = defaultdict(Counter)
    live = defaultdict(Counter)

    def add(stage, calls):
        for c in calls:
            key = (stage, c["model"])
            stats[key].update(usage(c))
            if c.get("cached") is False:
                live[key].update(usage(c))

    def verdict_calls(t):
        if t.get("reused"):
            return [dict(c, cached=True) for c in t["calls"] if "usage" in c]
        return t["calls"]

    for key, t in scored.items():
        for stage in ["planner", "writer"]:
            for call in json.loads((traces / stage / (key + ".json")).read_text())["calls"]:
                add(call.get("stage", stage), [call])
        add("judge", verdict_calls(t))
    for name, group in [("worked calibration", gold), ("generated calibration", samples)]:
        for t in group.values():
            add(name, verdict_calls(t))
    for x in media()["assets"].values():
        add("media", [dict(c, model=x["model"]) for c in x["calls"]])
    review_note = ("Judge usage is separate and included in the combined total."
                   if any(s == "judge" for s, _ in stats)
                   else "Only deterministic checks ran. No judge calls are included.")
    lines = [
        "# Model usage and cost",
        "",
        f"The final 500-request CSV has SHA-256 `{sha256((ROOT / 'output.csv').read_bytes()).hexdigest()}`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. {review_note} All per-request averages use 500 requests.",
        "",
        "## Scored workload",
        "",
        "Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.",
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
        "The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. Sample calibration calls are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.",
        "",
        *(lines[8:10] if gold or samples else []),
    ]
    for s, m in sorted(stats):
        if s not in generation + ["judge", "media"]:
            lines.append(line(s, m))
    lines += [
        "",
        "## Price basis",
        "",
        "- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.",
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
    (HERE / "usage_report.md").write_text(usage_report({}, {}, scored, traces), encoding="utf-8")


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--deterministic"]:
        deterministic_reports(REPLAY / "traces")
        sys.exit()
    groups = [load(mode) for mode in ("gold", "samples", "scored")]
    (HERE / "evaluation.md").write_text(results_report(*groups), encoding="utf-8")
    (HERE / "usage_report.md").write_text(usage_report(*groups), encoding="utf-8")
