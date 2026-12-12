"""Validate generated rows and compare sample decisions with the worked CSV."""
import argparse
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contract import parse_row, placements, validate
from evidence import DATA, ROOT, read_csv, requests
from spec import cents


def close(a, b):
    if a is None or b is None:
        return a is b
    return abs(Decimal(a) - Decimal(b)) <= Decimal("0.01")


def differences(row, gold):
    def amounts(r):
        return {k: cents(v["allocation_usd"]) for k, v in placements(r["allocations"]).items()}

    if amounts(row) != amounts(gold):
        yield "allocations"
    if cents(row["unallocated_budget_usd"]) != cents(gold["unallocated_budget_usd"]):
        yield "balance"
    actual = placements(row["decision_metrics"])
    expected = placements(gold["decision_metrics"])
    if actual.keys() != expected.keys():
        yield "metric placements"
    for key in actual.keys() & expected.keys():
        a, b = actual[key], expected[key]
        for field in ("primary", "secondary"):
            if not close(a[field]["value"], b[field]["value"]):
                yield f"{key} {field} value"
        if a["secondary"]["meets_limit"] is not b["secondary"]["meets_limit"]:
            yield f"{key} meets_limit"


def score(rows):
    gold = {r["case_id"]: parse_row(r) for r in read_csv(DATA / "sample_output.csv")}
    if rows.keys() != gold.keys():
        raise ValueError("Sample coverage differs from worked CSV")
    hits = predicted = expected = failures = pairs = 0
    print("case       precision    recall   matched/predicted/gold   decision")
    for key, reference in gold.items():
        row = rows[key]
        found = {r["source_id"] for r in row["evidence_refs"]}
        wanted = {r["source_id"] for r in reference["evidence_refs"]}
        n = len(found & wanted)
        hits += n
        predicted += len(found)
        expected += len(wanted)
        pairs += len(reference["decision_metrics"])
        errors = list(differences(row, reference))
        failures += bool(errors)
        print(f"{key:10} {n/max(1,len(found)):9.2%} {n/max(1,len(wanted)):9.2%}   "
              f"{n}/{len(found)}/{len(wanted)}   {', '.join(errors) or 'PASS'}")
    print(f"Overall    {hits/max(1,predicted):9.2%} {hits/max(1,expected):9.2%}   "
          f"{hits}/{predicted}/{expected}   {len(gold)-failures}/{len(gold)} cases, {pairs} pairs")
    return failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?", type=Path, default=ROOT / "output.csv")
    parser.add_argument("--samples", action="store_true")
    args = parser.parse_args()
    rows = validate(args.path, requests(args.samples))
    print(f"Contract PASS ({len(rows)} cases)")
    if args.samples:
        sys.exit(bool(score(rows)))
