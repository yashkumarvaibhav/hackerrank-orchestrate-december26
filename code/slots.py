"""Parse complete, mutually exclusive fixed-total inventory quotes from active notes."""

import re
from datetime import date, datetime, timedelta

from spec import Slot, cents


def signed_slots(e, limit_ids):
    slots = []
    for key in limit_ids:
        note = e.limits[key]["reason"] or ""
        prices = list(re.finditer(r"\b([\w-]+) costs \$(\d+(?:\.\d{1,2})?) total\b", note, re.IGNORECASE))
        if not prices or "mutually exclusive" not in note.lower():
            continue
        calendar = re.search(
            r"Start (\w+ \d+) and allow (\w+)(?: more)? days after delivery", note, re.IGNORECASE
        )
        if not calendar:
            raise ValueError("Missing delivery calendar for signed slots")
        year = e.request["as_of"][:4]
        start = datetime.strptime(year + " " + calendar[1], "%Y %B %d").date()
        words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
        lag = words.index(calendar[2].lower()) if calendar[2].isalpha() else int(calendar[2])
        for price in prices:
            end = note.find(".", price.end())
            quote = note[price.start() : end if end >= 0 else None]
            minimum = re.search(r"needs (\d+)(?: assigned users)? per arm", quote, re.IGNORECASE)
            capacity = re.search(r"has (\d+) [^,.]*?per arm in total", quote, re.IGNORECASE)
            rate = re.search(r"delivers? (\d+) per arm per day", quote, re.IGNORECASE)
            if not (minimum and capacity and rate and int(rate[1]) and int(minimum[1])):
                raise ValueError("Incomplete signed inventory")
            slots.append(
                Slot(
                    key,
                    quote,
                    price[1],
                    cents(price[2]),
                    int(minimum[1]),
                    int(capacity[1]),
                    int(rate[1]),
                    start.isoformat(),
                    lag,
                    e.request["decision_deadline"],
                )
            )
    return slots or None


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
