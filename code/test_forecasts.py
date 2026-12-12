"""Fixed inventory and pending cohort regressions. No provider or local cache needed."""

import json
import unittest
from dataclasses import asdict, replace

from evidence import Catalog, requests
from planner import AuditPlan, PortfolioPlan, compile_spec, packet
from solver import solve
from spec import Audit, Constraint, Leg, Option, Portfolio


def compile_choice(e, **choices):
    data = {
        "snapshots": [],
        "values": [],
        "constraints": [],
        "focus_deliveries": [],
        "calculations": [],
        "test": [],
    }
    return compile_spec(
        json.dumps(dict(data, **choices)),
        e,
        packet(e),
        PortfolioPlan if "portfolio" in choices else AuditPlan,
    )


def spend(result):
    return {(x["ad_variant_id"], x["scope"]["scope_id"]): x["allocation_usd"] for x in result["allocations"]}


class ForecastTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests()}

    def portfolio(self, key):
        e = self.catalog.packet(self.batch[key])
        question = e.request["question"]
        seattle, boston = [
            next(
                k
                for k, d in e.deliveries.items()
                if d["ad_id"] == ad and e.scopes[d["scope_id"]]["region"] == region
            )
            for ad, region in [("ad_13", "Seattle"), ("ad_12", "Boston")]
        ]
        a, b, c = "Seattle video", "Boston text", "Two-market bundle"
        options = [
            Option(
                a,
                [Leg(seattle, "60", 12, 3, 20)],
                [c],
                question[question.index(a) : question.index(b)].strip(),
            ),
            Option(
                b, [Leg(boston, "60", 8, 1, 20)], [c], question[question.index(b) : question.index(c)].strip()
            ),
            Option(
                c,
                [Leg(seattle, "42", 10, 1, 12), Leg(boston, "58", 7, 1, 18)],
                [a, b],
                question[question.index(c) : question.index("Buy each")].strip(),
            ),
        ]
        portfolio = Portfolio(options, "12" if "12% uninstall cap" in question else None)
        return e, compile_choice(e, portfolio=asdict(portfolio))

    def test_combined_and_local_limits(self):
        for key, expected, left, totals in [
            ("case_293", {("ad_13", "scope_291"): 60, ("ad_12", "scope_292"): 60}, 0, (20, 4, 40)),
            ("case_442", {("ad_13", "scope_293"): 42, ("ad_12", "scope_294"): 58}, 2000, (17, 2, 30)),
        ]:
            result = solve(*self.portfolio(key))
            self.assertEqual((spend(result), result["unallocated_cents"]), (expected, left))
            chosen = [f for f in result["calculations"] if f.get("selected")]
            self.assertEqual(
                [(f["projected_outcomes"], f["numerator"], f["denominator"]) for f in chosen], [totals]
            )

    def test_indivisible_and_current_caps(self):
        e, spec = self.portfolio("case_293")
        e.request = dict(e.request, budget_usd="99")
        self.assertEqual(spend(solve(e, spec)), {("ad_12", "scope_292"): 60})
        e.request["budget_usd"] = "300"
        e.limits[spec.limit_ids[0]]["max_spend_usd"] = 41
        self.assertEqual(spend(solve(e, spec)), {("ad_12", "scope_292"): 60})
        e.scopes["scope_292"]["max_spend_usd"] = 59
        self.assertFalse(spend(solve(e, spec)))

    def test_explicit_conflict_and_shared_ceiling(self):
        e, spec = self.portfolio("case_293")
        a, b, c = spec.portfolio.options
        a = replace(a, conflicts=[b.name, c.name])
        conflict = replace(spec, portfolio=Portfolio([a, b, c], None))
        self.assertEqual(solve(e, conflict)["unallocated_cents"], 2000)
        rule = Constraint("max_spend_cents", 9999, e.request["case_id"], [x.delivery_id for x in c.legs])
        self.assertEqual(solve(e, replace(spec, constraints=[rule]))["unallocated_cents"], 6000)

    def test_unquoted_price(self):
        e, spec = self.portfolio("case_293")
        option = spec.portfolio.options[0]
        option.legs[0] = replace(option.legs[0], price_usd="62")
        with self.assertRaises(ValueError):
            solve(e, spec)

    def test_cannot_drop_local_limit_or_bundle_leg(self):
        e, spec = self.portfolio("case_442")
        with self.assertRaises(ValueError):
            solve(e, replace(spec, portfolio=replace(spec.portfolio, market_cap_pct=None)))
        spec.portfolio.options[-1].legs.pop()
        with self.assertRaises(ValueError):
            solve(e, spec)

    def test_pending_bounds(self):
        for key, report, failures, ad in [
            ("case_642", "secondary-report_2494", 0, "ad_191"),
            ("case_643", "secondary-report_2497", 1, "ad_107"),
        ]:
            e = self.catalog.packet(self.batch[key])
            quote = f"The audit handoff records {failures} misroutes among the 98 adjudicated checkouts."
            audit = Audit(report, 98, failures, quote)
            spec = compile_choice(e, audit=asdict(audit))
            result = solve(e, spec)
            self.assertEqual([(k[0], v) for k, v in spend(result).items()], [(ad, 140)])
            s = next(m["secondary"] for m in result["decision_metrics"] if m["ad_variant_id"] == "ad_191")
            self.assertEqual(
                (
                    s["best_pct"],
                    s["worst_pct"],
                    s["additional_failures_allowed"],
                    s["denominator"],
                    s["meets_limit"],
                ),
                (failures, failures + 2, 2 - failures, 100, not failures),
            )
            self.assertIsNone(e.sources[report]["numerator"])
            with self.assertRaises(ValueError):
                solve(e, replace(spec, audit=replace(audit, adjudicated=101)))
