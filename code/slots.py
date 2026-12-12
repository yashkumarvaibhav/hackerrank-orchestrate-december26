"""Evaluate planner-supplied fixed-total alternatives against inventory and timing."""

from datetime import date, timedelta


def compare(slots, balance):
    options = []
    for s in slots:
        days = -(-s.required_per_arm // s.daily_per_arm)
        result = date.fromisoformat(s.start) + timedelta(days=days + s.reporting_days)
        capacity = min(
            s.available_per_arm,
            s.daily_per_arm
            * max(0, (date.fromisoformat(s.deadline) - date.fromisoformat(s.start)).days - s.reporting_days),
        )
        options.append(
            {
                "slot": s.name,
                "source_id": s.source_id,
                "total_usd": s.total_cents / 100,
                "required_per_arm": s.required_per_arm,
                "available_per_arm": s.available_per_arm,
                "daily_per_arm": s.daily_per_arm,
                "reporting_days": s.reporting_days,
                "result_date": result.isoformat(),
                "fits_budget": s.total_cents <= balance,
                "fits_inventory": s.required_per_arm <= s.available_per_arm,
                "fits_deadline": result.isoformat() <= s.deadline,
                "capacity_by_deadline": capacity,
            }
        )
    feasible = [x for x in options if x["fits_budget"] and x["fits_inventory"] and x["fits_deadline"]]
    best = max(feasible, key=lambda x: (x["capacity_by_deadline"], -x["total_usd"]), default=None)
    facts = {
        "slot_options": options,
        "selected_slot": best["slot"] if best else None,
        "remaining_budget_usd": balance / 100,
    }
    if best:
        facts.update(
            estimated_cost_usd=best["total_usd"],
            assigned_per_arm=best["capacity_by_deadline"],
            fits_budget=True,
            fits_inventory=True,
            fits_deadline=True,
            available_for_test_usd=balance / 100,
        )
    return facts
