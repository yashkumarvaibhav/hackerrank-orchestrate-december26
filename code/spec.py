"""Typed planner boundary. The default builder has no access to worked answers."""
import re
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
class QuotedValue:
    value: str
    quote: str


@dataclass(frozen=True)
class SlotQuote:
    source_id: str
    name: str
    quote: str
    total_usd: QuotedValue
    required_per_arm: QuotedValue
    available_per_arm: QuotedValue
    daily_per_arm: QuotedValue
    start: QuotedValue
    reporting_days: QuotedValue


@dataclass(frozen=True)
class Slot:
    source_id: str
    quote: str
    name: str
    total_cents: int
    required_per_arm: int
    available_per_arm: int
    daily_per_arm: int
    start: str
    reporting_days: int
    deadline: str
    evidence: SlotQuote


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
class Leg:
    delivery_id: str
    price_usd: str
    outcomes: int
    numerator: int
    denominator: int


@dataclass(frozen=True)
class Option:
    name: str
    legs: list[Leg]
    conflicts: list[str]
    quote: str


@dataclass(frozen=True)
class Portfolio:
    options: list[Option]
    market_cap_pct: str | None


@dataclass(frozen=True)
class Audit:
    report_id: str
    adjudicated: int
    failures: int
    quote: str


@dataclass(frozen=True)
class Mode:
    kind: Literal["standard", "portfolio", "audit"]
    quote: str


@dataclass(frozen=True)
class Conditional:
    kind: Literal["settled_zero"]
    ad_id: str
    quote: str


@dataclass(frozen=True)
class Requirement:
    source_id: str
    quote: str


@dataclass(frozen=True)
class Cue:
    quote: str


@dataclass(frozen=True)
class Intent:
    mode: Mode
    conditional: Conditional | None
    requirement: Requirement | None
    keep_cue: Cue | None


@dataclass(frozen=True)
class RequestIntent:
    engagement_target: Cue | None
    screen_text: Requirement | None
    video_edit: Cue | None
    second_variant: Cue | None
    instruction: Cue | None


@dataclass(frozen=True)
class Review:
    ad_id: str
    decision: Literal["pass", "fail"]
    field: str
    quote: str
    why: str


@dataclass(frozen=True)
class Reviews:
    ads: list[Review]


@dataclass(frozen=True)
class Observation:
    asset: str
    sha256: str
    question: str
    answer: str
    start_ms: int | None
    end_ms: int | None
    zoom_region: str | None = None


@dataclass(frozen=True)
class SourceRole:
    source_id: str
    kind: Literal["approval", "backup", "other_limit", "partial", "replacement", "other_report"]
    quote: str


@dataclass(frozen=True)
class SourceRoles:
    roles: list[SourceRole]

    def verify(self, sources):
        if len(self.roles) != len(sources) or {r.source_id for r in self.roles} != set(sources):
            raise ValueError("Classify every supplied source exactly once")
        for r in self.roles:
            field, value = next(iter(sources[r.source_id].items()))
            if (field == "reason") != (r.kind in ("approval", "backup", "other_limit")):
                raise ValueError("Invalid role for source type")
            if not r.quote.strip() or r.quote not in value:
                raise ValueError("Quote a contiguous passage from this source")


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

    portfolio: Portfolio | None = None
    audit: Audit | None = None

    intent: Intent | None = None
    request_intent: RequestIntent | None = None
    reviews: Reviews | None = None
    proposal_quote: str | None = None
    observations: list[Observation] | None = None
    slots: list[Slot] | None = None
    source_roles: SourceRoles | None = None

    def blocked_placements(self, e):
        """A signed placement note governs its own scope, not every use of the same ad."""
        if not self.reviews:
            return set()
        failed = {x.ad_id for x in self.reviews.ads if x.decision == "fail"}
        requirement = self.intent.requirement
        scopes = None
        if requirement.source_id in e.limits:
            # A signed hard stop for an individual line cannot suppress that ad in another market.
            if e.limits[requirement.source_id]["max_spend_usd"] == 0:
                return {
                    (e.limits[k]["ad_id"], e.limits[k]["scope_id"])
                    for k in self.limit_ids
                    if e.limits[k]["ad_id"] in failed
                    and e.limits[k]["max_spend_usd"] == 0
                    and requirement.quote in (e.limits[k]["reason"] or "")
                }
            scopes = {
                e.limits[k]["scope_id"]
                for k in self.limit_ids
                if requirement.quote in (e.limits[k]["reason"] or "")
            }
        return {
            (d["ad_id"], d["scope_id"])
            for d in (e.deliveries[x.delivery_id] for x in self.snapshots)
            if d["ad_id"] in failed and (scopes is None or d["scope_id"] in scopes)
        }

    @classmethod
    def parse(cls, obj, evidence):
        spec = decode(cls, obj)
        spec.validate(evidence)
        return spec

    def validate(self, e):
        decode(DecisionSpec, asdict(self))
        if self.source_roles:
            from rationale import source_fields
            self.source_roles.verify(source_fields(e, self))
        if self.request_intent:
            from intent import validate_routing
            validate_routing(e, self.request_intent)
        if self.observations and not self.reviews and not (
            self.request_intent and self.request_intent.video_edit
        ):
            raise ValueError("Inspection without review")
        if self.intent:
            from intent import creative_fields, validate_intent, validate_reviews

            validate_intent(e, self.intent)
            actual = "portfolio" if self.portfolio else "audit" if self.audit else "standard"
            if self.intent.mode.kind != actual or bool(self.intent.requirement) != bool(self.reviews):
                raise ValueError("Plan does not implement the quoted intent")
            if self.reviews:
                validate_reviews(self.reviews, creative_fields(e, self.observations))
        elif self.reviews:
            raise ValueError("Review without approval requirement")
        if self.proposal_quote is not None and (
            not self.proposal_quote.strip() or self.proposal_quote not in e.request["question"]
        ):
            raise ValueError("Unquoted proposal request")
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
        if self.audit or self.portfolio:
            if (
                self.booking != "divisible"
                or (self.audit and self.portfolio)
                or e.request["secondary_operator"] != "<="
            ):
                raise ValueError("Incompatible forecast rules")
            question = e.request["question"]
        if self.audit:
            a = self.audit
            selected = [x for x in self.snapshots if x.secondary_id == a.report_id]
            r = e.sources.get(a.report_id, {})
            if (
                len(selected) != 1
                or r["numerator"] is not None
                or not r["denominator"]
                or not a.failures <= a.adjudicated <= r["denominator"]
                or a.quote not in question
                or len(a.quote) > 200
                or not re.search(rf"\b{a.failures}\b.*?\b{a.adjudicated}\b", a.quote)
            ):
                raise ValueError("Invalid pending audit or unquoted counts")
            d = e.deliveries[selected[0].delivery_id]
            if sum(all(e.deliveries[k][f] == d[f] for f in ("scope_id", "ad_id")) for k in expected) != 1:
                raise ValueError("Audit requires an isolated cohort")
        if self.portfolio:
            options = self.portfolio.options
            names = {x.name for x in options}
            if (
                not options
                or len(names) != len(options)
                or e.request["objective"] != "max_confirmed_outcomes"
            ):
                raise ValueError("Expected distinct fixed volume options")
            cap = self.portfolio.market_cap_pct
            # Do not let a missing or swapped local ceiling loosen a signed rule.
            explicit = re.search(
                r"(\d+(?:\.\d+)?)%[^.!?%]{0,50}?(?:each|every|per)[ -](?:funded )?market\b",
                question,
                re.IGNORECASE,
            )
            if explicit and (cap is None or Decimal(cap) != Decimal(explicit[1])):
                raise ValueError("Missing or incorrect per-market ceiling")
            if cap is not None and (
                not 0 <= Decimal(cap) <= 100 or not re.search(rf"(?<![\d.]){re.escape(cap)}%", question)
            ):
                raise ValueError("Unquoted market cap")
            for option in options:
                q = option.quote
                if (
                    not option.legs
                    or not option.name
                    or option.name not in q
                    or q not in question
                    or len(q) > 500
                    or set(option.conflicts) - (names - {option.name})
                ):
                    raise ValueError("Invalid option quote or conflicts")
                prices = [cents(v) for v in re.findall(r"\$(\d+(?:\.\d+)?)", q)]
                if sorted(prices) != sorted(cents(leg.price_usd) for leg in option.legs):
                    raise ValueError("Quote each fixed price exactly once")
                for leg in option.legs:
                    if leg.delivery_id not in expected:
                        raise ValueError("Ineligible forecast")
                    d = e.deliveries[leg.delivery_id]
                    if (
                        not leg.denominator
                        or leg.numerator > leg.denominator
                        or cents(leg.price_usd) <= 0
                        or not re.search(rf"\b{re.escape(d['ad_id'])}\b", q)
                        or e.scopes[d["scope_id"]]["region"] not in q
                        or any(
                            not re.search(rf"\b{v}\b", q)
                            for v in (leg.outcomes, leg.numerator, leg.denominator)
                        )
                    ):
                        raise ValueError("Invalid forecast counts, placement or price")
        if self.slots:
            from planner import compile_slots

            if self.test or self.slots != compile_slots([x.evidence for x in self.slots], e, self.limit_ids):
                raise ValueError("Signed inventory does not match current terms")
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


def final_outcome(e, did):
    """A single reconciled count supersedes earlier open notices for the same event."""
    rows = list(matching(e, did, "outcome_reports"))
    settled = [r for r in rows if r["count"] is not None]
    if len(settled) != 1 or len(rows) < 2:
        return None
    final = settled[0]
    if (final["settles_on"] or "") <= e.request["as_of"] and all(
        r is final or r["reported_on"] < final["reported_on"] for r in rows
    ):
        return final["report_id"]
    return None


def default_spec(e):
    def unique(did, kind):
        rows = list(matching(e, did, kind))
        if kind == "outcome_reports" and (key := final_outcome(e, did)):
            return key
        # Abstain on ambiguous versions until a planner resolves the definition.
        return rows[0]["report_id"] if len(rows) == 1 else None

    choices = [Snapshot(did, unique(did, "outcome_reports"), unique(did, "secondary_reports"))
               for did in eligible(e)]
    values = [Value(kind, cents(e.request[column]), e.request["case_id"])
              for kind, column in (("outcome", "outcome_value_usd"), ("incentive", "incentive_cost_usd"))
              if e.request[column]]
    return DecisionSpec(choices, current_limits(e), [], values, [], [])
