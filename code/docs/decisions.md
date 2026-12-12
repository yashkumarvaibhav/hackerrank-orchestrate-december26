# Decision log · 12 December 2026

## Today

The planned hybrid has one planner call and one writing call per case. No cross-case batching. Only exceptions may trigger a bounded extra lookup. Media interpretation will be cached separately by asset. **This foundation runs entirely locally and makes zero model calls.**

- [Evidence](../evidence.py) indexes the eight read-only databases and briefs once per run. `Catalog.packet(request)` exposes the question, brief, scopes, ads with ordered media_paths, deliveries with all visible snapshots and definitions, active and superseded limit history, comparison → arm → assignments and a source lookup. The delivery's video_segment_metrics retain original millisecond bounds. Historical rows must be delivered, published and, for limits, effective by the inclusive as_of date. Future settlement dates remain visible on published notices. Untimed catalog entries and briefs are static context. Detached peers are linked through campaign membership and never funded.
- [Decision spec](../spec.py) provides `schema()` for JSON Schema and `DecisionSpec.parse(payload, evidence)` for type and provenance checks. Use null IDs to abstain. The default builder selects a report only when exactly one visible row matches the requested event and stage or metric. The choice remains explicit for each eligible delivery, even with no eligible spend. Limits use greatest effective date, then publication date. The builder uses explicit CSV unit values only. Spec constraints can exclude placements, require a count or set a shared cent cap. Values carry a source and optional ad override. Focus deliveries can include contextual evidence.
- [Solver](../solver.py) validates the spec, pools selected counts and spend by ad and scope, and compares the unrounded fraction against the inclusive limit. It ranks qualified historical outcomes or positive net contribution per cent and fills divisible inventory in descending efficiency order, breaking ties by ad and scope ID. It respects request balance, shared and placement caps, exclusion, zero capacity and minimum counts. A missing dollar cap adds no numeric restriction. Money stays in integer cents through allocation. Ratios use exact fractions before rounding for display. Test feasibility uses the post-rollout balance and never reduces that balance. Optional calculation results remain in the API for the future writer.
- [Runner](../main.py) calls `plan(evidence, builder)` for one case at a time. An exception in packet creation, planning or serialization produces empty arrays, the full balance and a diagnostic with the exception type in stderr and rationale. The next case still runs. No output patching. The runner never reads sample_output.csv.
- [Validator](../contract.py) checks CSV and JSON shape, coverage, duplicates, status and limit consistency, visible source IDs, spend eligibility, numeric caps and budget conservation. [Scorer](../evaluation/main.py) compares placements by ad and scope, ignoring list order. Money must match exactly. Primary and secondary values allow absolute error ≤0.01, null must match null, and meets_limit must agree. Evidence precision and recall use distinct source IDs per case. Overall scores sum intersections and set sizes across cases, so an ID reused in two cases counts once in each.

Run from the repository root with Python 3.10+ and the standard library. Use a temporary sample file to preserve the scored output.

```sh
sample_file=$(mktemp)
python3 code/main.py --samples --output "$sample_file"
python3 code/evaluation/main.py --samples "$sample_file"
python3 -m unittest discover -s code -v
python3 code/main.py
python3 code/evaluation/main.py
```

## Measured

| Check | Result |
|---|---|
| Sample allocations and balances | 37/37 exact, zero fallbacks |
| Sample metrics | 270/270 pairs matched with both values within tolerance and identical limit flags |
| Evidence source IDs | 711 matches, 715 predicted, 752 expected. Micro precision 99.44%, recall 94.55% |
| Sample contract | 37/37 pass |
| Scored contract | 500/500 pass, zero fallbacks. 448 rows fund at least one placement and 52 hold all funds. No scored gold available. |
| Regression tests | 9 passed, including a forced middle-case failure followed by a successful allocation |

The sample scorer prints each case separately. Lower recall includes uncited creative details, peer evidence and unfunded alternatives. Source overlap measures ID coverage only. It does not establish whether a written claim follows from a cited source.

To reproduce only the failure test, run `python3 -m unittest discover -s code -k middle_exception -v`. [The test](../test_foundation.py) injects RuntimeError on the second planner invocation of three, reads the generated CSV back through the validator and verifies the full unallocated balance, empty allocation, diagnostic and funded third row.

## Not built

- No model integration, prompt, extra lookup loop, multimodal inspection or persistent media cache. The current index stores ordered file paths. Creative and comparison arrays remain empty and rationale is a generic historical summary.
- No interpretation of free-text approvals, shared commercial terms, signed contributions, cohort compatibility, audit exceptions or requested tests by the default builder. No inferred dollar conversion for positive unit capacity. Report source validation checks membership and identity, not whether prose supports every planner-supplied number.
- No fixed-block or bundle optimizer, cross-market projected guardrails, full experiment readout or general optimization of overlapping caps. The historical greedy policy assumes divisible spend and compatible selected cohorts. Contract success on scored data is not evidence of decision accuracy.
- No submission evaluation verdicts, scored traces, model usage report or upload. The sample scorer and structural validator are development checks.
