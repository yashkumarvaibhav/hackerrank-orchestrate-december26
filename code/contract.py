"""Independent CSV structure, evidence visibility and booking checks."""
import csv
import json
from decimal import Decimal
from pathlib import Path

from evidence import Catalog
from spec import cents, current_limits

HEADER = ("case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale")


STATUSES = {"confirmed", "pending", "unavailable", "partial_window", "projected"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value):
    return type(value) in (int, Decimal) and Decimal(value).is_finite()


def text(value):
    return isinstance(value, str) and bool(value.strip())


def pair(item):
    return item["ad_variant_id"], item["scope"]["scope_id"]


def placements(items):
    indexed = {pair(x): x for x in items}
    require(len(indexed) == len(items), "Duplicate placement")
    return indexed


def invalid_number(token):
    raise ValueError(f"Invalid JSON number {token}")


def parse_row(row):
    require(None not in row and all(v is not None for v in row.values()), "Wrong CSV width")
    result = {}
    for name, value in row.items():
        if name.endswith("_json"):
            require("\n" not in value and "\r" not in value, "Multiline JSON")
            items = json.loads(value, parse_float=Decimal, parse_constant=invalid_number)
            require(isinstance(items, list) and all(isinstance(i, dict) for i in items), name)
            result[name[:-5]] = items
        else:
            result[name] = value
    return result


def validate_metric(m, req):
    for name, expected, unit in (
        ("primary", req["objective"], "count" if req["objective"] == "max_confirmed_outcomes" else "USD"),
        ("secondary", req["secondary_metric"], "percent"),
    ):
        obj = m[name]
        require(obj["name"] == expected and obj["unit"] == unit, "Metric name or unit")
        status, value = obj["status"], obj["value"]
        require(status in STATUSES, "Metric status")
        if status in ("confirmed", "projected"):
            require(number(value), "Expected numeric metric")
        elif status in ("pending", "unavailable"):
            require(value is None, "Expected null metric")
        else:
            require(value is None or number(value), "Partial metric")
    s = m["secondary"]
    require(s["operator"] == req["secondary_operator"] and number(s["limit"])
            and s["limit"] == Decimal(req["secondary_limit_pct"]), "Secondary rule")
    flag = s["meets_limit"]
    if s["status"] in ("confirmed", "projected"):
        require(type(flag) is bool, "Missing limit result")
        rate = s["value"]
        if s.get("denominator") is not None:
            n, d = s["numerator"], s["denominator"]
            require(type(d) is int and d > 0 and type(n) is int and n >= 0, "Invalid review counts")
            rate = Decimal(100 * n) / d
            require(abs(rate - s["value"]) <= Decimal("0.01"), "Rate disagrees with counts")
        require(flag == (rate <= s["limit"] if s["operator"] == "<=" else rate >= s["limit"]),
                "Incorrect limit flag")
    else:
        require(flag is None, "Indeterminate result must have null flag")


def validate_row(row, e):
    req = e.request
    require(text(row["rationale"]), "Missing rationale")
    metrics = placements(row["decision_metrics"])
    allocations = placements(row["allocations"])
    known = {(d["ad_id"], d["scope_id"]) for d in e.deliveries.values()}
    for key, m in metrics.items():
        require(key in known, "Unknown placement")
        validate_metric(m, req)
    left = cents(row["unallocated_budget_usd"])
    require(left >= 0, "Negative balance")
    total = left
    used = {}
    limits = {(r["ad_id"], r["scope_id"]): r for r in (e.limits[k] for k in current_limits(e))}
    for key, allocation in allocations.items():
        ad, sid = key
        require(key in known and e.scopes[sid]["eligible"] and e.ads[ad]["ad_source"] == "campaign",
                "Ineligible allocation")
        require(number(allocation["allocation_usd"]), "Expected numeric allocation")
        amount = cents(allocation["allocation_usd"])
        require(amount > 0, "Nonpositive allocation")
        require(key in metrics and metrics[key]["secondary"]["meets_limit"] is True
                and metrics[key]["primary"]["status"] in ("confirmed", "projected"), "Unsupported spend")
        total += amount
        used[sid] = used.get(sid, 0) + amount
        cap = e.scopes[sid]["max_spend_usd"]
        require(cap is None or used[sid] <= cents(cap), "Scope cap exceeded")
        if key in limits:
            limit = limits[key]
            cap = limit["max_spend_usd"]
            require(limit["remaining_capacity"] != 0 and (cap is None or amount <= cents(cap)),
                    "Ad limit exceeded")
    require(total == cents(req["budget_usd"]), "Budget mismatch")
    for ref in row["evidence_refs"]:
        require(ref["source_id"] in e.sources and text(ref["detail"]), "Unknown or empty reference")
    for item in row["creative_recommendations"]:
        require((item["ad_variant_id"] is None or item["ad_variant_id"] in e.ads)
                and text(item["element"]) and text(item["proposed_change"]), "Creative recommendation")
    for item in row["comparisons"]:
        for name in ("arms", "varied", "held_fixed"):
            require(isinstance(item[name], list) and item[name] and all(map(text, item[name])), name)
        require(len(set(item["arms"])) >= 2, "Missing arms")
        if item["status"] == "analyzed":
            require(set(item["arms"]) == set(e.arms[item["comparison_id"]])
                    and text(item["finding"]), "Invalid historical comparison")
        else:
            require(item["status"] == "proposed" and item["comparison_id"] is None
                    and text(item["decision_rule"]), "Invalid proposal")
            if {"estimated_cost_usd", "available_for_test_usd", "fits_budget"} & item.keys():
                cost = cents(item["estimated_cost_usd"])
                require(cost >= 0 and cents(item["available_for_test_usd"]) == left
                        and item["fits_budget"] is (cost <= left), "Test budget")
            if "fits_deadline" in item:
                require(type(item["fits_deadline"]) is bool, "Test deadline")


def validate(path, batch):
    expected = {r["case_id"]: r for r in batch}
    catalog = Catalog()
    results = {}
    require(b"\r" not in Path(path).read_bytes(), "Expected LF line endings")
    with open(path, encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(reader.fieldnames == list(HEADER), "Wrong header")
        for raw in reader:
            key = raw["case_id"]
            require(key in expected and key not in results, f"Unexpected or duplicate ID {key}")
            try:
                row = parse_row(raw)
                validate_row(row, catalog.packet(expected[key]))
            except (KeyError, ValueError, TypeError, ArithmeticError) as exc:
                raise ValueError(f"{key}: {exc}") from exc
            results[key] = row
    require(results.keys() == expected.keys(), "Missing cases")
    return results
