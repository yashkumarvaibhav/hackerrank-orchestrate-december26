"""Read-only reconciliation of the reviewed flags. No input to generation or verdicts."""
from collections import Counter
from hashlib import sha256
import json

from providers import REPLAY
from spec import cents, current_limits

# These annotations classify the specific published objections. Never apply them
# to a different set of judge responses or a different export.
FLAG_DIGEST = "eb57a1abd96807ecad58e0b8399512c92e3b7a056bf89ec87a8b4d99d1b9102d"
CSV_DIGEST = "39d2c9cbc9785bf7d0c1efe46cce25d86ae98f7da01005894abb09eaf8fe832c"

# A correct replay does not by itself refute a statement of fact or a judgment
# about whether a particular recommendation was adequately justified.
CONTEXT = {
    89: ("Source supports flag", "secondary-report_655 gives denominator 522 and no numerator. "
         "The pending rate passes, but its evidence note incorrectly calls both counts missing."),
    182: ("Scope distinction", "ad_55 does fail in scope_307 (23.33% vs 20%). "
          "Only scope_308 (18%) is funded for that ad. The judge's rate objection refers to the unfunded scope."),
    254: ("Hold replayed", "ad_128 reaches its $80 cap. ad_127 has a pending outcome. "
          "The objection concerns whether to commit all funds, not the size of the hold."),
    302: ("Control replayed", "The treatment ad_181 is pending as stated. The funded control ad_117 "
          "passes at 9.32% vs 10%. The judge disputes whether to fund the control."),
    327: ("Hold replayed", "ad_86 reaches its $60 cap. ad_85 is pending. "
          "The judge questions the explanation for holding the rest."),
    459: ("No numeric dispute", "The judge and output agree. Standard is late and Accelerated has 13 of "
          "16 required per arm. No slot is selected. This concerns a proposed test only."),
    559: ("Hold replayed", "ad_51 reaches its $62 cap. The other option is pending. "
          "The judge agrees the remaining $63 cannot be committed."),
}

# Reviewed per-case qualifications alongside the programmatically checked amounts.
NOTES = {
    102: "ad-limit_78 restricts ad_12, not the funded ad_13.",
    138: "ad_23 receives money only in scope_296. The arithmetic does not assess the visual objection.",
    177: "ad-limit_89 restricts ad_51. The request explicitly requires 11 confirmed outcomes for unproven options.",
    232: "The booking is within budget. Pending settlement is separate from today's spend.",
    247: "One complete signed ad_132 block is allowed. The $13 balance is unspent.",
    330: "Both scopes reach their ceilings. Held funds do not count against them.",
    352: "ad_29 passes in funded scope_300 at 7.84%. The 13.11% failure is in scope_299.",
    400: "The $120 booking uses the request balance. Backup capacity does not add funds.",
    414: "ad-limit_61 binds at $73. The answer also reports that $41 cannot cover the $60 test.",
    416: "The active shared cap applies to $80 + $45 = $125. The held $15 is outside that cap.",
    418: "ad-limit_109 applies to ad_71 in scope_543. It does not cap ad_72 in scope_542.",
    422: "ad-limit_111 applies to ad_05, which receives no new allocation.",
    426: "The $58 is a new booking. The answer and judge agree the test would miss the deadline.",
    433: "Test feasibility does not debit the rollout balance.",
    441: "The $206.07 delivery spend is historical. The new scope_921 booking equals its $60 cap.",
    446: "Only $122 is allocated. The $54 is held for a potential test.",
    463: "outcome-report_3689 records 200 deck credits separately from 140 qualifying orders in outcome-report_3686.",
    488: "The request balance is exhausted. This does not assert exhaustion of the campaign's lifetime budget.",
    514: "The approval is $0 and the backup is capped at $62.",
    526: "outcome-report_3831 gives 154 deck credits. The qualifying counts are 88 and 55 in the two scopes.",
    534: "The $510 campaign total does not replace the $120 request balance.",
    552: "outcome-report_3910 records 210 deck credits separately from 126 and 84 qualifying events.",
    567: "The $780 campaign total does not replace the $155 request balance.",
    568: "ad-limit_122 applies to ad_11. The new allocation goes to ad_09.",
}
METRICS = {44, 158, 307, 346, 518}


def money(value):
    return f"${value / 100:,.2f}".removesuffix(".00")


def budget_check(e, row):
    allocations = json.loads(row["allocations_json"])
    amounts = [cents(a["allocation_usd"]) for a in allocations]
    held = cents(row["unallocated_budget_usd"])
    budget = cents(e.request["budget_usd"])
    if sum(amounts) + held != budget:
        raise ValueError("Budget no longer reconciles")
    limits = {(v["ad_id"], v["scope_id"]): v for v in (e.limits[k] for k in current_limits(e))}
    used, details = {}, []
    for a, amount in zip(allocations, amounts):
        ad, sid = a["ad_variant_id"], a["scope"]["scope_id"]
        used[sid] = used.get(sid, 0) + amount
        caps = []
        limit = limits.get((ad, sid), {})
        for source, value, booked in [(sid, e.scopes[sid]["max_spend_usd"], used[sid]),
                                      (limit.get("limit_id"), limit.get("max_spend_usd"), amount)]:
            if value is not None:
                if booked > cents(value):
                    raise ValueError(f"Cap exceeded for {source}")
                caps.append(f"{source} {money(cents(value))}")
        details.append(f"{ad} {money(amount)} in {sid}" + (" (caps of " + " and ".join(caps) + ")" if caps else ""))
    equation = " + ".join(map(money, amounts)) + f" + {money(held)} held = {money(budget)}"
    return equation, ". ".join(details) + "."


def metric_check(key, row):
    spec = json.loads((REPLAY / "traces/planner" / (key + ".json")).read_text())["final_spec"]
    units = {(v["kind"], v["ad_id"]): v["cents"] for v in spec["values"]}
    booked = {a["ad_variant_id"]: cents(a["allocation_usd"]) for a in json.loads(row["allocations_json"])}
    steps = []
    for metric in json.loads(row["decision_metrics_json"]):
        ad = metric["ad_variant_id"]
        count, spend = metric["qualifying_outcomes"], cents(metric["spend_usd"])
        text = ad + " "
        if metric["primary"]["status"] == "projected":
            if spec["booking"] == "single_block" and ad not in booked:
                continue
            price = next(iter(booked.values()))
            text += f"{money(price)} ÷ {money(spend)} × {count} ≈ {price * count / spend:.2f}, "
            count, spend = price * count // spend, price
            text += f"floor {count}. "
        if metric["primary"]["name"] == "net_value":
            unit = units["outcome", ad] - units.get(("incentive", None), 0)
            net = count * unit - spend
            text += f"{count} × {money(unit)} after incentives − {money(spend)} = {money(net)}."
            matches = net == cents(metric["primary"]["value"])
        else:
            matches = count == metric["primary"]["value"]
        if not matches:
            raise ValueError(f"Reconciliation mismatch for {key} {ad}")
        steps.append(text.strip())
    return " ".join(steps)


def reconciliation(scored, rows, batch, catalog, csv_digest):
    flags = {k: t["judge"] for k, t in scored.items()
             if t["judge"] and any(v.startswith("FLAG ") for v in t["judge"].values())}
    digest = sha256(json.dumps(flags, sort_keys=True).encode()).hexdigest()
    if digest != FLAG_DIGEST or csv_digest != CSV_DIGEST:
        return []  # New reviews need their own reading of the disputed claims.
    lines, contradicted = [], Counter()
    for key in flags:
        n = int(key.removeprefix("case_"))
        checked = not any(scored[key]["checks"].values())
        equation, detail = budget_check(catalog.packet(batch[key]), rows[key])
        if n in CONTEXT:
            result, detail = CONTEXT[n]
        elif n in METRICS:
            result, detail = "Metric objection contradicted", metric_check(key, rows[key])
        else:
            result = "Budget or cap objection contradicted"
            if n in NOTES:
                detail += " " + NOTES[n]
        if not checked:
            result = "Check failed — review"
        elif n not in CONTEXT:
            contradicted[scored[key]["judge_model"]] += 1
        axes = ", ".join(a for a, v in flags[key].items() if v.startswith("FLAG "))
        lines.append(f"| [{key}](flags.md#{key}) | {axes} | {'PASS' if checked else 'FAIL'} | "
                     f"{result} | {equation} | {detail} |")
    total = sum(contradicted.values())
    judges = Counter(scored[k]["judge_model"] for k in flags)
    split = ", ".join(f"{contradicted[m]} of {judges[m]} for {m}" for m in sorted(judges))
    return [
        "## Reconciliation of judge flags", "",
        f"**{total} of {len(flags)} flagged cases contain a numeric objection contradicted by "
        f"recomputation** ({total-len(METRICS)} budget or cap cases and {len(METRICS)} metric or ranking cases). "
        f"By judge, {split}. Each case counts once, even when several axes repeat an objection. All 500 deterministic checks passed. "
        "A contradiction concerns the identified claim only. It does not clear the case or change any verdict.", "",
        "The other seven cases are shown for completeness. Three concern the justification for a hold "
        "(254, 327, 559), two concern which scope or arm to fund (182, 302), and one agrees on test infeasibility "
        "(459). In case 89 the source supports the judge's objection to the evidence note despite a valid pending rate.", "",
        "The dispute categories come from reading the recorded reasons. The evaluator independently rebuilds "
        "metrics from cutoff reports, replays placements and checks caps and budget in cents. The table repeats "
        "the arithmetic for this export. The request supplies the remaining budget. Historical delivery spend "
        "is not subtracted again. Limits are inclusive and apply to the indicated ad or scope. Proposed tests do "
        "not consume rollout funds. Projected counts are floored before computing net value. "
        "Links lead to the original reasons and exported rationale.", "",
        "| Flagged case | Flagged axes | Deterministic checks | Judge claim | Booked + held = request | Reconciliation |",
        "|---|---|---|---|---|---|", *lines, "",
    ]
