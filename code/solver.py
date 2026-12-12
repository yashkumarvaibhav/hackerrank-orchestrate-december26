"""Exact historical arithmetic and divisible rollout allocation."""

from collections import defaultdict
from datetime import date, timedelta
from fractions import Fraction

from evidence import Evidence
from spec import DecisionSpec, cents


def placement(pair):
    return {"ad_variant_id": pair[0], "scope": {"scope_id": pair[1]}}


def displayed(number):
    return None if number is None else float(round(number, 2))


def test_facts(t, balance):
    cost = 2 * t.media_per_arm_cents + t.setup_cents
    facts = {
        "estimated_cost_usd": cost / 100,
        "available_for_test_usd": balance / 100,
        "fits_budget": cost <= balance,
        "shortfall_cents": max(0, cost - balance),
        "surplus_cents": max(0, balance - cost),
        "affordable_per_arm_cents": max(0, balance - t.setup_cents) // 2,
        "setup_cents": t.setup_cents,
        "media_per_arm_cents": t.media_per_arm_cents,
    }
    if t.required_per_arm is not None:
        if t.available_per_arm is not None:
            facts["fits_inventory"] = t.required_per_arm <= t.available_per_arm
        if t.start and t.daily_per_arm and t.reporting_days is not None:
            days = -(-t.required_per_arm // t.daily_per_arm)
            end = date.fromisoformat(t.start) + timedelta(days=days + t.reporting_days)
            facts["result_date"] = end.isoformat()
            if t.deadline:
                facts["fits_deadline"] = end <= date.fromisoformat(t.deadline)
    return facts


def status(rows, field, cutoff):
    if any(r is None for r in rows):
        return "unavailable"
    if any((r["settles_on"] or "") > cutoff for r in rows):
        return "pending" if any(r[field] is None for r in rows) else "partial_window"
    return "unavailable" if any(r[field] is None for r in rows) else "confirmed"


def solve(e: Evidence, spec: DecisionSpec):
    spec.validate(e)
    req = e.request
    budget = cents(req["budget_usd"])
    objective = req["objective"]
    op = req["secondary_operator"]
    threshold = Fraction(req["secondary_limit_pct"])
    values = {(v.kind, v.ad_id): v.cents for v in spec.values}
    reservation = spec.booking == "full_reservation"
    block = spec.booking == "single_block"
    prices = {}
    groups, refs, pairs = defaultdict(list), {}, {}
    metrics, candidates, facts = [], [], []

    def cite(key, detail):
        if key is not None:
            refs[key] = detail

    cite(req["case_id"], f"Budget, objective and secondary limit as of {req['as_of']}")
    for x in spec.snapshots:
        d = e.deliveries[x.delivery_id]
        pair = d["ad_id"], d["scope_id"]
        pairs[x.delivery_id] = pair
        groups[pair].append(x)
    limits = {}
    for key in spec.limit_ids:
        row = e.limits[key]
        limits[row["ad_id"], row["scope_id"]] = row
        cite(key, row["reason"])
    for v in spec.values:
        if v.source_id not in refs:
            cite(v.source_id, f"{v.kind} unit value")
    for c in spec.constraints:
        if c.source_id not in refs:
            cite(c.source_id, c.kind)
    for key in spec.focus_deliveries:
        cite(key, "Delivery selected for review")
    for key, arms in e.arms.items():
        cite(key, f"Recorded assignments for {len(arms)} arms")
    for pair, choices in groups.items():
        ad, sid = pair
        cite(sid, f"{e.scopes[sid]['region']} eligibility and placement cap")
        spend = sum(cents(e.deliveries[x.delivery_id]["spend_usd"]) for x in choices)
        outcomes = [e.sources.get(x.outcome_id) for x in choices]
        reviews = [e.sources.get(x.secondary_id) for x in choices]
        for x, o, r in zip(choices, outcomes, reviews):
            if o:
                count = "pending" if o["count"] is None else o["count"]
                cite(x.outcome_id, f"{x.delivery_id} {o['event']} count {count}")
            if r:
                count = "pending" if r["numerator"] is None else f"{r['numerator']}/{r['denominator']}"
                cite(x.secondary_id, f"{x.delivery_id} {r['metric']} {count}")
        primary = status(outcomes, "count", req["as_of"])
        secondary = status(reviews, "numerator", req["as_of"])
        n = sum(o["count"] for o in outcomes) if primary == "confirmed" else None
        num = den = rate = passed = None
        if secondary == "confirmed":
            num = sum(r["numerator"] for r in reviews)
            den = sum(r["denominator"] for r in reviews)
            if den and len({r["window_days"] for r in reviews}) == 1:
                rate = Fraction(100 * num, den)
                passed = rate <= threshold if op == "<=" else rate >= threshold
            else:
                secondary = "unavailable"
        unit = values.get(("outcome", ad), values.get(("outcome", None)))
        incentive = values.get(("incentive", ad), values.get(("incentive", None), 0))
        net = (unit - incentive) * n - spend if unit is not None and n is not None else None
        if reservation and unit is not None and n is not None and spend:
            projected = budget * n // spend
            net = projected * (unit - incentive) - budget
            primary = "projected"
            facts.append(
                dict(
                    **placement(pair),
                    projected_outcomes=projected,
                    price_cents=budget,
                    contribution_cents=unit,
                    incentive_cents=incentive,
                    net_cents=net,
                )
            )
        cost = Fraction(spend, 100 * n) if n else None
        value = {
            "cost_per_outcome": cost,
            "max_confirmed_outcomes": n,
            "net_value": Fraction(net, 100) if net is not None else None,
        }[objective]
        if block:
            limit = limits.get(pair)
            value = None
            if limit and limit["max_spend_usd"] is not None and n is not None and spend:
                prices[pair] = cents(limit["max_spend_usd"])
                value = prices[pair] * n // spend
                primary = "projected"
                facts.append(dict(**placement(pair), projected_outcomes=value, price_cents=prices[pair]))
        if primary == "confirmed" and value is None:
            primary = "unavailable"
        metrics.append(
            dict(
                **placement(pair),
                spend_usd=spend / 100,
                qualifying_outcomes=n,
                primary={
                    "name": objective,
                    "value": displayed(value),
                    "status": primary,
                    "unit": "count" if objective == "max_confirmed_outcomes" else "USD",
                },
                secondary={
                    "name": req["secondary_metric"],
                    "value": displayed(rate),
                    "unit": "percent",
                    "status": secondary,
                    "operator": op,
                    "limit": float(threshold),
                    "meets_limit": passed,
                    "numerator": num,
                    "denominator": den,
                },
            )
        )
        extra = {}
        if rate is not None:
            extra["margin_pct"] = displayed(abs(rate - threshold))
            if num < den:
                extra["one_more_pct"] = displayed(Fraction(100 * (num + 1), den))
            if num:
                extra["one_fewer_pct"] = displayed(Fraction(100 * (num - 1), den))
            extra["complement_pct"] = displayed(100 - rate)
            if primary == "confirmed" and n and net is not None:
                extra["one_reversal_usd"] = (net - unit + incentive) / 100
        if "limit_count" in spec.calculations and rate is not None:
            bound = threshold * den / 100
            extra["limit_count"] = int(bound) if op == "<=" else -(-bound // 1)
        if "one_fewer" in spec.calculations and rate is not None and num:
            extra["one_fewer"] = displayed(Fraction(100 * (num - 1), den))
        if "cost_per_outcome" in spec.calculations:
            extra["cost_per_outcome"] = displayed(cost)
        if "net_per_dollar" in spec.calculations:
            extra["net_per_dollar"] = (
                displayed(Fraction(net, budget if reservation else spend))
                if net is not None and spend and (not reservation or budget)
                else None
            )
        if extra:
            facts.append({**placement(pair), **extra})
        if not passed or not n or not spend or primary not in ("confirmed", "projected"):
            continue
        if block:
            score = value
        elif reservation:
            score = net
        else:
            score = Fraction(net if objective == "net_value" else n, spend)
        if score > 0:
            candidates.append((score, pair))

    scope_room = {
        s: budget if row["max_spend_usd"] is None else cents(row["max_spend_usd"])
        for s, row in e.scopes.items()
    }
    restrictions = [(c, {pairs[k] for k in c.delivery_ids}) for c in spec.constraints]
    remaining = [c.amount for c in spec.constraints]
    allocations = []
    counts = {(m["ad_variant_id"], m["scope"]["scope_id"]): m["qualifying_outcomes"] for m in metrics}
    for _, pair in sorted(candidates, key=lambda item: (-item[0], item[1])):
        ad, sid = pair
        amount = min(budget, scope_room[sid])
        limit = limits.get(pair)
        if limit:
            if limit["max_spend_usd"] is not None:
                amount = min(amount, cents(limit["max_spend_usd"]))
            if limit["remaining_capacity"] == 0:
                amount = 0
        shared = []
        for i, (c, targets) in enumerate(restrictions):
            if pair not in targets:
                continue
            if c.kind == "max_spend_cents":
                amount = min(amount, remaining[i])
                shared.append(i)
            elif c.kind == "exclude" or counts[pair] < c.amount:
                amount = 0
        if block and amount != prices[pair]:
            continue
        if amount <= 0 or (reservation and amount != cents(req["budget_usd"])):
            continue
        for i in shared:
            remaining[i] -= amount
        scope_room[sid] -= amount
        budget -= amount
        allocations.append(dict(**placement(pair), allocation_usd=amount / 100))
        for x in groups[pair]:
            cite(x.delivery_id, f"Observed spend for {ad} in {sid}")
        if block or reservation:
            break
    funded = {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in allocations}
    winners = [m for m in metrics if (m["ad_variant_id"], m["scope"]["scope_id"]) in funded]
    if len(winners) > 1:
        booked_n = sum(m["qualifying_outcomes"] for m in winners)
        booked_spend = sum(cents(m["spend_usd"]) for m in winners)
        facts.append(
            {
                "funded_historical_count": booked_n,
                "funded_historical_spend_usd": booked_spend / 100,
                "pooled_cost_usd": displayed(Fraction(booked_spend, 100 * booked_n)),
            }
        )
    if spec.test:
        facts.append(test_facts(spec.test, budget))
        for key in spec.test.source_ids:
            if key not in refs:
                cite(key, "Test terms")
    return {
        "allocations": allocations,
        "unallocated_cents": budget,
        "decision_metrics": metrics,
        "evidence_refs": [{"source_id": k, "detail": v} for k, v in refs.items()],
        "calculations": facts,
    }
