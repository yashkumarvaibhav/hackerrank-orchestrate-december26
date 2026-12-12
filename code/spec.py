"""Typed planner boundary. The default builder has no access to worked answers."""
from dataclasses import MISSING, asdict, dataclass, fields, is_dataclass
from datetime import date
from decimal import Decimal
from types import UnionType
from typing import Literal, get_args, get_origin, get_type_hints


def cents(amount):
    value = Decimal(str(amount)) * 100
    if not value.is_finite() or value != int(value):
        raise ValueError("Expected a whole number of cents")
    return int(value)


@dataclass(frozen=True)
class Snapshot:
    delivery_id: str
    outcome_id: str | None
    secondary_id: str | None


@dataclass(frozen=True)
class Value:
    kind: Literal["outcome", "incentive"]
    cents: int
    source_id: str
    ad_id: str | None = None


@dataclass(frozen=True)
class Constraint:
    kind: Literal["max_spend_cents", "min_outcomes", "exclude"]
    amount: int
    source_id: str
    delivery_ids: list[str]  # Shared across their distinct ad/scope pairs.


@dataclass(frozen=True)
class TestInputs:
    media_per_arm_cents: int
    setup_cents: int
    source_ids: list[str]
    start: str | None = None
    deadline: str | None = None
    required_per_arm: int | None = None
    available_per_arm: int | None = None
    daily_per_arm: int | None = None
    reporting_days: int | None = None


@dataclass(frozen=True)
class DecisionSpec:
    snapshots: list[Snapshot]
    limit_ids: list[str]
    constraints: list[Constraint]
    values: list[Value]
    focus_deliveries: list[str]
    calculations: list[Literal["cost_per_outcome", "net_per_dollar", "limit_count",
                               "one_fewer", "test_feasibility"]]
    test: TestInputs | None = None
    booking: Literal["divisible", "full_reservation", "single_block"] = "divisible"

    @classmethod
    def parse(cls, obj, evidence):
        spec = decode(cls, obj)
        spec.validate(evidence)
        return spec

    def validate(self, e):
        decode(DecisionSpec, asdict(self))
        expected = set(eligible(e))
        if {x.delivery_id for x in self.snapshots} != expected or len(self.snapshots) != len(expected):
            raise ValueError("Expected one snapshot selection per eligible delivery")
        for x in self.snapshots:
            for kind, key in (("outcome_reports", x.outcome_id), ("secondary_reports", x.secondary_id)):
                if key is not None and key not in {r["report_id"] for r in matching(e, x.delivery_id, kind)}:
                    raise ValueError(f"Wrong or invisible report {key}")
        if set(self.focus_deliveries) - e.deliveries.keys():
            raise ValueError("Unknown focus delivery")
        if set(self.limit_ids) != set(current_limits(e)) or len(set(self.limit_ids)) != len(self.limit_ids):
            raise ValueError("Missing or stale placement limits")
        for c in self.constraints:
            if not c.delivery_ids or set(c.delivery_ids) - expected or c.source_id not in e.sources:
                raise ValueError("Invalid constraint targets or source")
        seen = set()
        for v in self.values:
            key = v.kind, v.ad_id
            if key in seen or v.source_id not in e.sources or (v.ad_id is not None and v.ad_id not in e.ads):
                raise ValueError("Invalid or duplicate unit value")
            seen.add(key)
        if 'test_feasibility' in self.calculations and self.test is None:
            raise ValueError("Missing test inputs")
        if self.booking == "single_block" and e.request["objective"] != "max_confirmed_outcomes":
            raise ValueError("Single block requires a volume objective")
        if self.booking == "full_reservation" and (
                e.request["objective"] != "net_value" or not e.request["incentive_cost_usd"]):
            raise ValueError("Full reservation requires net contribution and incentive")
        if self.test:
            t = self.test
            if not t.source_ids or set(t.source_ids) - e.sources.keys() or t.daily_per_arm == 0:
                raise ValueError("Invalid test source or throughput")
            for day in (t.start, t.deadline):
                if day is not None:
                    date.fromisoformat(day)


def schema(tp=DecisionSpec):
    """Generate JSON Schema from the same field definitions used for decoding."""
    origin, args = get_origin(tp), get_args(tp)
    if origin is UnionType:
        return {"anyOf": [schema(arg) for arg in args]}
    if origin is list:
        return {"type": "array", "items": schema(args[0])}
    if origin is Literal:
        return {"type": "string", "enum": list(args)}
    if is_dataclass(tp):
        return {"type": "object", "additionalProperties": False,
                "properties": {k: schema(v) for k, v in get_type_hints(tp).items()},
                "required": [f.name for f in fields(tp) if f.default is MISSING]}
    if tp is int:
        return {"type": "integer", "minimum": 0}
    return {"type": {str: "string", type(None): "null"}[tp]}


def decode(tp, value):
    """Strict JSON decoder driven by the dataclass schema, including nested fields."""
    origin, args = get_origin(tp), get_args(tp)
    if origin is UnionType and type(None) in args:
        return None if value is None else decode(args[0], value)
    if is_dataclass(tp) and isinstance(value, dict):
        hints = get_type_hints(tp)
        if value.keys() - hints.keys():
            raise ValueError(f"Unknown {tp.__name__} fields")
        try:
            return tp(**{k: decode(hints[k], v) for k, v in value.items()})
        except TypeError as exc:
            raise ValueError(f"Missing {tp.__name__} fields") from exc
    if origin is list and isinstance(value, list):
        return [decode(args[0], x) for x in value]
    if origin is Literal and value in args:
        return value
    if (tp is int and type(value) is int and value >= 0) or (tp is str and type(value) is str):
        return value
    raise ValueError(f"Invalid value for {tp}")


def eligible(e):
    for did, d in e.deliveries.items():
        if e.scopes[d["scope_id"]]["eligible"] and e.ads[d["ad_id"]]["ad_source"] == "campaign":
            yield did


def matching(e, did, kind):
    for r in e.reports(did, kind):
        if kind == "outcome_reports":
            if r["stage"] == "outcome" and r["event"] == e.request["success_event"]:
                yield r
        elif r["metric"] == e.request["secondary_metric"]:
            yield r


def current_limits(e):
    current = {}
    for row in e.limits.values():
        pair = row["ad_id"], row["scope_id"]
        rank = row["effective_on"], row["reported_on"]
        if pair not in current or rank > current[pair][0]:
            current[pair] = rank, row["limit_id"]
    return [x[1] for x in current.values()]


def default_spec(e):
    def unique(did, kind):
        rows = list(matching(e, did, kind))
        # Abstain on ambiguous versions until a planner resolves the definition.
        return rows[0]["report_id"] if len(rows) == 1 else None

    choices = [Snapshot(did, unique(did, "outcome_reports"), unique(did, "secondary_reports"))
               for did in eligible(e)]
    values = [Value(kind, cents(e.request[column]), e.request["case_id"])
              for kind, column in (("outcome", "outcome_value_usd"), ("incentive", "incentive_cost_usd"))
              if e.request[column]]
    return DecisionSpec(choices, current_limits(e), [], values, [], [])
