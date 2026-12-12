"""Stratified development benchmark. No scored labels enter the planner."""
from concurrent.futures import ThreadPoolExecutor
from time import monotonic

from evidence import Catalog, requests
from providers import Client, META, GEMINI, WORK, save


def batches():
    """Round-robin by exploration family, without hand-picked contrast cases."""
    from itertools import zip_longest
    from evaluation.run_report import families
    from evidence import ROOT

    by_id = {r["case_id"]: r for r in requests()}
    groups = families(ROOT / "code/docs/exploration.md", by_id.keys())
    selected = [by_id[key] for row in zip_longest(*groups.values()) for key in row if key is not None]
    return requests(True), selected[:30]


def resolve(model, output, offline=False):
    """Independent calls, up to six in flight. No prompts contain multiple cases."""
    from planner import Planner
    client = Client([model], offline=offline)
    planner = Planner(client, output / "traces")
    catalog = Catalog()
    batch = sum(batches(), [])
    start = monotonic()
    with ThreadPoolExecutor(6) as pool:
        specs = list(pool.map(lambda r: planner(catalog.packet(r)), batch))
    save(output / "resolve.json", {"seconds": monotonic()-start})
    return dict(zip((r["case_id"] for r in batch), specs))


def generate(output, specs=None):
    from main import run, plan
    from contract import validate
    from spec import default_spec
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    start = monotonic()
    for label, batch in zip(("samples", "pilot"), batches()):
        path = output / (label + ".csv")

        def choose(e):
            return default_spec(e) if specs is None else specs[e.request["case_id"]]

        failures = run(batch, path, lambda e: plan(e, choose))
        if failures:
            raise RuntimeError("Unexpected runner fallback")
        rows.append(validate(path, batch))
    return rows, monotonic()-start


def summary(rows, baseline, output, elapsed):
    import json
    from contract import parse_row
    from evaluation.main import differences
    from evidence import DATA, read_csv
    from spec import cents

    def amounts(row):
        return sorted((v["ad_variant_id"], v["scope"]["scope_id"], cents(v["allocation_usd"]))
                      for v in row["allocations"])

    def read(path):
        return json.loads(path.read_text(encoding="utf-8"))

    samples, pilot = rows
    gold = [parse_row(row) for row in read_csv(DATA / "sample_output.csv")]
    moves = [k for k in pilot if amounts(pilot[k]) != amounts(baseline[1][k])]
    report = dict(sample_matches=sum(not list(differences(samples[r["case_id"]], r)) for r in gold),
                  pilot_changed=moves, pilot_empty=sum(not r["allocations"] for r in pilot.values()),
                  sample_empty=sum(not r["allocations"] for r in samples.values()),
                  seconds=round(elapsed, 2))
    for kind, group in (("samples", samples), ("pilot", pilot)):
        traces = [read(output / "traces" / (k + ".json")) for k in group
                  if (output / "traces" / (k + ".json")).exists()]
        calls = [call for t in traces for call in t["calls"]]
        usage = [c["usage"] for c in calls if "usage" in c]
        report[kind] = dict(validation_errors=sum(len(t["validation_errors"]) for t in traces),
                            repairs=sum(t["repair_retries"] for t in traces),
                            fallbacks=[k for k,t in zip(group, traces) if t["fallback"]],
                            transport_errors=sum("error" in c for c in calls),
                            calls=len(usage), cached=sum(bool(c.get("cached")) for c in calls),
                            input_tokens=sum(u.get("prompt_tokens", 0) for u in usage),
                            output_tokens=sum(u.get("completion_tokens", 0) for u in usage),
                            total_tokens=sum(u.get("total_tokens", 0) for u in usage))
    save(output / "summary.json", report)
    return report


def benchmark(model, output, offline=False):
    from providers import compact
    baseline, elapsed = generate(output / "default")
    print("default", compact(summary(baseline, baseline, output / "default", elapsed)), flush=True)
    folder = output / model
    start = monotonic()
    specs = resolve(model, folder, offline)
    rows, _ = generate(folder, specs)
    report = summary(rows, baseline, folder, monotonic()-start)
    print(model, compact(report), flush=True)


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument("model", choices=[META, GEMINI])
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--output", type=Path, default=WORK / "benchmark")
    args = parser.parse_args()
    benchmark(args.model, args.output, args.offline)
