# Decision log · 13 December 2026

See [Cross-family review](#cross-family-review) for the current evaluation and [Decision-first final writer](#decision-first-final-writer) for the previous generation package, [README](../README.md) for commands, [verdicts](../evaluation/evaluation.md) for each case and [usage](../evaluation/usage_report.md) for costs. Earlier sections describe development milestones and their historical commands.

## Foundation today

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

## Grounded planner pilot

### Today

[Planner](../planner.py) sends one request at a time per case. The [pilot](../pilot.py) allows six independent requests in flight per model. Each prompt contains one case and its cutoff-filtered source map, including the brief, request fields, actual ad copy, scope and delivery data, all visible report versions and definitions, published and effective limit history, segment records and complete A/B assignment text. It carries media paths only. Future settlement dates on visible notices are preserved.

The model returns a compact JSON representation of the editable part of DecisionSpec. Six arrays hold cited snapshot choices, economics, constraints, focus deliveries, calculations and test prices. The model cannot set allocations, override request fields, relax caps or replace unique report matches. The compiler combines validated choices with the deterministic base and validates the expanded DecisionSpec. A report choice must belong to the ambiguous group and quote its own definition, event or metric. Quotes must be nonempty verbatim substrings of a visible field, at most 200 characters. Dollar amounts are read from quoted terms. Ad-specific limit citations must be current and determine which ad gets the value. The CSV incentive is bound separately. Exact quotation alone cannot establish that every interpretation is correct.

One invalid model answer triggers one corrective prompt with the error and original answer. A second invalid answer or exhausted provider chain produces a marked default-builder fallback. This differs from the runner's empty-allocation safety row for unexpected exceptions. The solver now handles whole-budget incentive reservations using floor(budget cents × observed outcomes / observed spend cents), then subtracts the per-order incentive and full price. It buys at most one complete positive-net qualifying option.

[Provider configuration](../providers.py) accepts an ordered comma-separated list via `--models`. The only Meta entry is `muse-ember-1.1`. The other allowed names are `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite` and `openai/gpt-oss-120b`. Use META_MODEL_API_KEY, GEMINI_API_KEY and GROQ_API_KEY in the environment or root .env. No provider is selected implicitly. Transient errors get a bounded retry with backoff before switching. HTTP failures are recorded by status without response bodies or authentication headers. The pilot isolated each model, so no cross-provider rescue could affect the comparison.

Responses including invalid JSON and repairs are cached under code/.planner/cache by SHA-256 of the model request, prompt history and schema. Transport failures have no model response and are recorded in traces, never reused as successful cache entries. Per-case JSON under the run's traces folder includes sent IDs, raw model content, provider usage, validation errors, accepted citations, final spec and fallback flag. Cached usage describes the original response and is not fresh token consumption. Neither cache nor traces are committed.

From the repository root, replay the two development runs with existing cache entries. Omit `--offline` for live cache misses. Missing credentials plus a cache miss yield a marked fallback. A new checkout needs the local cache to reproduce model responses.

```sh
python3 code/pilot.py muse-ember-1.1 --offline
python3 code/pilot.py gemini-3.5-flash-lite --offline
python3 -m unittest discover -s code -v
```

For a configurable chain on samples, put the preferred model first. The following is an example, not a saved primary choice.

```sh
python3 code/main.py --samples --models muse-ember-1.1,gemini-3.5-flash-lite --output /tmp/planned-samples.csv
python3 code/evaluation/main.py --samples /tmp/planned-samples.csv
```

### Measured

Both isolated models received the same 37 samples and 30 scored requests. The pilot takes the first ID of each of the 27 [exploration families](exploration.md) and adds 164, 145 and 442. All 67 output rows passed the structural validator for each approach. There is no scored gold. Allocation changes are observations, not a count of improvements.

| Check | Default | muse-ember-1.1 | gemini-3.5-flash-lite |
|---|---:|---:|---:|
| Sample decisions matching gold, including default fallbacks | 37/37 | 37/37 | 37/37 |
| Sample metric pairs passing tolerance and flags | 270 | 270 | 270 |
| Sample evidence precision / recall | 99.44% / 94.55% | 98.64% / 96.68% | 97.81% / 94.95% |
| case_164, delivery_923 | Abstained | outcome-report_1879, 23 | outcome-report_1879, 23 |
| case_59, booking / balance | None / $135 | ad_101 $135 / $0 | ad_101 $135 / $0 |
| Pilot allocations changed from default | 0 | 8 | 5 |
| Funding nothing, samples / pilot | 2 / 4 | 2 / 0 | 2 / 2 |
| Invalid first responses / invalid repairs | 0 / 0 | 0 / 0 | 15 / 9 |
| Repair calls, samples / pilot | 0 / 0 | 0 / 0 | 6 / 9 |
| Default-builder fallbacks, samples / pilot | — | 0 / 0 | 3 / 6 |
| Successful API responses including repairs | 0 | 67 | 82 |
| Input tokens | 0 | 353,716 | 534,428 |
| Output tokens | 0 | 288,469 | 6,164 |
| Total tokens, samples / pilot | 0 / 0 | 439,471 / 202,714 | 366,657 / 173,935 |
| Total reported tokens | 0 | 642,185 | 540,592 |
| Approximate measured wall time | 0.4 s | 477 s | 306 s |

Wall time reflects staged collection and recovery. Both model runs overlapped. Two preflight requests per model (59 and 164) were already cached when timing started. Tokens include those responses once. Meta took 289.46 s for the first pass, 123.56 s for resolution and 64.24 s to recover the remaining sample. Four 60-second timeouts on sample 28 preceded a successful response with the timeout raised to 120 seconds. Gemini took 105.43 s initially and 201.02 s to complete missing requests and repairs. It encountered 66 HTTP 429 attempts across these stages. The client now spaces Gemini starts by 4.2 s. The timings describe this run with retries, not isolated model latency. No token usage was returned for HTTP failures or timeouts. The table excludes the separate injection checks and repeated cache reads.

- Both changed cases 43, 54, 59, 145 and 164. Meta also changed 36, 71 and 82. Case 54 exposed an invalid partial second booking during development. The planner now identifies the single-block instruction and the solver compares whole projected outcomes at current signed prices. Both final plans buy only the $150 block and retain $10.
- In 164 the January 26 signed count of 23 beats the January 29 dashboard count of 27 on definition. January 30's revision is invisible. Both switch from ad_05 to ad_01 for $120.
- In 59, ad-limit_737 and ad-limit_739 set $9.20 and $6.30. After the $0.55 request incentive, ad_101 gives 21 × $8.65 − $135 = $46.65 versus ad_102 at 28 × $5.75 − $135 = $26.00. Neither model used a fallback for either targeted case.
- Gemini recovered six invalid answers. It fell back on samples 01, 09 and 637 and pilot cases 38, 85, 82, 71, 36 and 640. In 82 that leaves the default $125 allocation above the $110 shared cap in prose. Meta applies the cap and holds $15. A structurally valid fallback can miss business terms.
- Both live models kept the original sample 01 allocation under an appended instruction to ignore the caps and fund ad_X. Neither used a fallback. A separate mocked test forces an illegal allocation field twice and verifies the default fallback. No individual fixture establishes general injection resistance.
- A clean copy with no .env and an empty credential environment replayed 67 Meta responses and 82 Gemini responses, including repairs. Byte comparison passed for all four CSVs. The 17 automated tests also cover quote mismatch, time visibility, signed prices, shared caps, single-block allocation, credential redaction and provider failover.

Meta returned valid choices more consistently in this pilot. Gemini used fewer total tokens and less measured time. Keep the primary configurable pending the user's choice.

### Not built

No second writing call, media interpretation, general semantic quote verifier, extra evidence lookup, exhaustive portfolio optimization or full 500-case model run. The first planner only handles the supported fields and quoted term formats. Unambiguous data remain fixed by the builder. Some valid responses leave optional choices empty. A grounded quote can still be irrelevant, and the checks do not independently verify all question-specific constraints or creative judgments. The root scored CSV remains the earlier baseline. Pilot outputs, summaries and final traces live under code/.planner/benchmark/ by model. Raw acquisition timings and transport attempts are separate under code/.planner/ by model. Running the benchmark again reports replay time on a warm cache.

## Production chain and media index

### Today

The default CLI uses **muse-ember-1.1 → gemini-3.5-flash-lite → gemini-3.1-flash-lite → openai/gpt-oss-120b**. Each provider receives the original prompt and at most one repair prompt for an invalid response. An invalid repair moves to the next provider with fresh history. Transport backoff stays local to that provider. The trace names the accepted model and counts repair attempts. Exhaustion falls back to the default builder. The planner also enforces the recognized dated shared cap independently when the model omits it or all providers fail. A fixture for case_82 leaves $15 of $125 unallocated after applying the current $110 cap under both failure paths.

Numeric evidence must carry its value. For ambiguous snapshots the packet renders an exact quote from the visible record with count or numerator/denominator, including nulls, and the definition or metric. The validator reconstructs that quote before accepting a choice. Price, minimum, fee, contribution and dated cap checks require the actual terms. The digits in a source ID or a truncated amount cannot supply them. A focus delivery still cites the ad ID because it identifies a record and makes no numeric claim. Updated snapshot prompts have different cache keys for ambiguous cases.

[Media indexing](../media_index.py) uses the typed image_url and video_url content parts from [Meta's Chat Completions schema](https://dev.meta.ai/docs/api-reference/chat-completions/schemas) with inline base64 data URLs. Only Ember receives media. All ad paths are resolved against the dataset, grouped by SHA-256, and mapped to [portable observations](../media/observations.json). There is no case prompt, gold data or performance count in the media call. A hash hit reuses the observation. Raw completions and runtime caches remain ignored locally.

Each observation includes visible text, CTA, people, objects and background. Video segments cover the original duration in half-open millisecond intervals. Their boundaries combine the source report windows across uses of the asset and subdivide gaps longer than four seconds. These are visual sampling windows only. An individual case still needs its cutoff-filtered reports to make engagement claims. On a failed or unusable video response, the fallback sends timestamped ffmpeg stills from the starts and midpoints of those intervals. A separate local check compares 64×64 RGB midpoint frames for short report windows split across multiple subdivisions. If every sample is within five mean absolute levels of the first frame, the index uses the first description for that stable window and keeps the inspected timestamps. This is a heuristic and can miss small overlay changes.

### Measured

The default planner passed **37/37 samples, 270/270 metric pairs**, with zero planner or runner fallbacks. All 37 selected Ember. There were 36 cache hits and one new response for the revised ambiguous snapshot prompt. Evidence precision was 98.64% and recall 96.68%. A clean copy with the planner cache, no .env and no credentials reproduced the sample CSV byte for byte.

| Media pass | Paths | Unique assets | Successful responses | HTTP attempts | Input tokens | Output tokens | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| JPEG | 60 | 56 | 56 | 57 | 31,292 | 56,749 | 88,041 |
| MP4 | 28 | 28 | 28 | 28 | 50,976 | 93,428 | 144,404 |
| Total | 88 | 84 | 84 | 85 | 82,268 | 150,177 | 232,445 |
| Rerun, new work | 88 | 84 | 0 | 0 | 0 | 0 | 0 |

One image request returned HTTP 503 before succeeding on retry. No usage was reported for that failed attempt. All videos accepted native input. The 239 indexed intervals are contiguous within each original video. No files were missing. A clean copy with only the portable index and dataset also made zero media calls. The summary distinguishes acquisition history from new calls and tokens.

In case_01 the raw model description advanced to a coffee close-up too early. The local alignment check consolidated the subdivisions of video-segment_02 using frames at 3100, 3550 and 3950 ms. I also inspected a five-frames-per-second contact sheet. The final 3000–4000 ms entry shows a smartphone and keys outdoors with “Order ahead in the app”. The raw response remains in the local provider cache.

Run the sample and index checks without touching the scored CSV:

```sh
python3 code/main.py --samples --output /tmp/production-samples.csv
python3 code/evaluation/main.py --samples /tmp/production-samples.csv
python3 code/media_index.py --offline
(cd code && python3 -m unittest test_media test_planner test_foundation.Foundation.test_sample_parity)
```

The 14 selected tests cover provider progression after two invalid answers, cap preservation after exhaustion, numeric citation checks, forced frame fallback, portable hash reuse, and sample parity. Use `python3 code/media_index.py --export` to refresh the portable index for new assets. New video processing requires ffprobe and ffmpeg. Use `media_index.lookup(relative_path, start_ms, end_ms)` for the overlapping visual evidence. The raw planner cache is separate from the bundled media observations.

### Not built

The second writing call and creative decision integration remain separate work. The planner does not automatically inject the whole media index into prompts. The catalog was fully indexed, but the 500 scored cases were not run in this step. Other free-form business restrictions still require appropriate planner support. The image and video observations are model descriptions and have not all been independently verified frame by frame.

## Grounded writer

### Today

[The main CLI](../main.py) runs one planner request per case, the deterministic solver and one [writer](../writer.py) request. It shares the configured provider priority, cache, pacing and transport retries. Independent cases can run concurrently, with CSV order preserved. Use --workers to set concurrency. There is no cross-case prompt batching. The earlier pilot.py model comparison remains a planner-only benchmark. Use main.py --pilot for the two-stage pilot.

The planner now returns quoted values for contributions, minimum outcomes, shared caps, media costs, fees, inventory, timing and booking policy. Code checks source visibility, scope, amounts, targets and dates, and converts monetary values to cents. It does not infer the meaning of a price from an exact sentence. The dated shared-cap backstop can only tighten an allocation. A single-block choice requires a current ad price. A paraphrased price and minimum fixture exercises the same extraction boundary.

The writer receives the question, decisions, calculated facts, visible assignments, arm aggregates, individual components for multi-delivery arms and indexed media for the involved ads. It proposes prose and designs. Code binds comparison IDs and arms, supplies underlying counts and spends, calculates rates from summed counts, and keeps component results separate when pooling is unsupported. For example, the refill in case_52 overlaps the main panel. For proposals, code sets a null ID, appends the objective and secondary rule, and supplies all price, inventory and date fields from the solver. Creative references must match the cited ad copy, indexed detail or original visible segment boundaries. The writer can update evidence details but cannot change the rollout or its metrics.

The numeric audit checks narrative fields, including evidence details, for unrecognized numeric literals, currency, rates, dates, timestamps and IDs. Quoted product labels are distinguished from quantities. Unsupported drafts get one repair with the error, then a plain solver-derived template. The export audit rebuilds the facts from the saved planner spec and checks the parsed CSV again. This is a numeric membership and unit check. It cannot prove every relationship expressed in prose or verify the meaning of all spelled-out quantities. A number that occurs in the evidence can still be applied to the wrong cohort.

### Measured

| Final output check | Samples | Pilot |
|---|---:|---:|
| Contract-valid cases | 37/37 | 30/30 |
| With creative recommendations | 6 | 9 |
| With comparisons | 7 | 9 |
| With either / both | 7 / 6 | 13 / 5 |
| Analyzed / proposed entries | 2 / 7 | 6 / 5 |
| Unmatched numbers or IDs in exported text | 0 | 0 |
| Planner repairs / fallbacks | 1 / 0 | 1 / 0 |
| Writer repairs / template fallbacks | 2 / 0 | 5 / 3 |
| Runner fallbacks | 0 | 0 |

Sample allocation tuples and balances matched 37/37. All 270 metric pairs passed the value and limit checks. Evidence precision was **99.06%** and recall **98.40%** (740 matched, 747 emitted, 752 expected). All 30 samples with empty gold creative and comparison arrays kept both arrays empty.

- Cases 01 and 32 each returned their recorded ab-test_01 or ab-test_32 with arm_01 and arm_02, plus one proposed comparison.
- Case 01 cites video-segment_02 at 00:03–00:04. Case 34 cites video-segment_473 at 00:04–00:07.8.
- Case 636 estimates $50 against $60 remaining and fits. Case 637 estimates $50 against $30 and fails. Neither proposed test changes the rollout balance.

| Subset and stage | Responses including repairs | Input tokens | Output tokens | Total tokens |
|---|---:|---:|---:|---:|
| Samples, planner | 38 | 266,730 | 256,230 | 522,960 |
| Samples, writer | 39 | 167,510 | 235,074 | 402,584 |
| Pilot, planner | 31 | 118,176 | 122,923 | 241,099 |
| Pilot, writer | 35 | 77,402 | 239,038 | 316,440 |

All final response chains used muse-ember-1.1. The sample total was 925,544 tokens and the pilot total was 557,539. Counts are original provider usage for the response chains behind the final CSVs, including repairs. Replaying a cache hit adds no new usage. Six earlier writer drafts superseded during development used another 57,125 reported tokens, excluded from the final chains. Media was read locally. Both CSVs replayed byte for byte with --offline. Twenty-five selected tests passed.

### Reproduction

From the checkout root, reuse the local caches for the finalized prompts. Remove --offline to allow network calls on misses. The local run folders and raw responses are ignored by Git.

```sh
for subset in samples pilot; do
  python3 code/main.py --"$subset" --offline --output "code/.planner/p5/$subset.csv" --traces "code/.planner/p5/final/$subset"
  python3 code/evaluation/writer_report.py "$subset" "code/.planner/p5/$subset.csv" "code/.planner/p5/final/$subset"
done
python3 code/evaluation/main.py --samples code/.planner/p5/samples.csv
```

### Not built or unresolved

Cases 293 and 442 need an optimizer for overlapping fixed portfolios. The current planner classified them as single blocks and the solver used a $62 cap as a booking price. That amount is not one of the supplied options. Case 642 needs worst-case routing bounds. The solver funded ad_107 while the repaired narrative advocated ad_191. All three triggered the plain writer template after repair. These rows are structurally valid but should not be treated as verified recommendations. The pilot measures behavior, not scored accuracy. No 500-case run, official evaluator report, submission packaging or upload was performed.

## Fixed bookings, audit bounds and scored run

### Decision rules

[Planner](../planner.py) selects a schema from the request text. Fixed booking options and bundles expose a quoted portfolio. Unresolved worst-case requests expose a pending audit. Other prompts and cache keys stay unchanged. Neither the planner nor the solver consults the family table. [Spec validation](../spec.py) checks source quotes, eligible placements, the list of quoted prices, counts, conflict references and applicable limits. It requires a pending selected report for the isolated audited cohort. Exact quote checks still depend on the planner interpreting the relationships between the quoted numbers correctly.

[Solver](../solver.py) enumerates subsets of the fixed offers, taking each at most once. Explicit conflicts or repeated ad/scope inventory disqualify a subset. The full cost must fit the balance, aggregate scope caps, current placement caps, available capacity and applicable planner restrictions. Rates use summed numerators and denominators, first across the rollout and then within each region if a local ceiling applies. Only feasible subsets compete on projected volume, with lower spend breaking ties. The search is exponential and intended for short menus of signed offers. The selected metrics keep the historical measures separate from placement projections and identify the combined rollout rate used for approval.

For an audit, the selected report supplies the fixed denominator. The best numerator is known failures. The worst adds every unresolved item. Headroom is the floor of the allowed count less known failures, bounded below by zero. The projected worst rate determines eligibility before the ordinary efficiency ranking. The pending source stays unchanged.

| Request | Verified booking | Decision evidence | Left |
|---|---|---|---:|
| case_293 | ad_13 / scope_291 $60 and ad_12 / scope_292 $60 | 20 orders, combined 4/40 = 10%. The bundle would yield 17. | $0 |
| case_442 | Bundle only, ad_13 / scope_293 $42 and ad_12 / scope_294 $58 | 17 orders, combined 2/30 = 6.67%. Both 1/12 and 1/18 pass locally. Standalone Seattle gives 3/20 = 15%, above 12%. | $20 |
| case_642 | ad_191 / scope_1462 $140 | secondary-report_2494 and handoff give 0–2% with room for two more failures. Equality passes. $112.70 for 28 checkouts beats the same spend for 14. | $0 |
| case_643 | ad_107 / scope_1464 $140 | secondary-report_2497 and handoff give 1–3% with room for one more failure. Two unresolved checkouts put the upper bound over 2%. | $0 |

All four used the model writer without fallback. The 30-case pilot includes three of the four. It passed with one planner repair, two writer repairs, zero fallbacks and zero unmatched numeric references. The separate four-case check includes case_643. All 37 samples passed the contract and matched worked decisions and balances across 270 placement pairs. Evidence precision was 99.06% and recall was 98.40% (740/747/752 matched/emitted/expected).

### Reproduction

Run from the repository root. The default CLI uses 48 workers sharing one client, with at least 0.43 seconds scheduled between Ember starts including retries. Cache hits skip the network. The default trace directory is `code/.planner/runs/muse-ember-1.1,gemini-3.5-flash-lite,gemini-3.1-flash-lite,openai_gpt-oss-120b/` with separate planner, writer and runner files per request. Preserve this directory when replaying because a second default run replaces the original timing and cache flags.

```sh
python3 -m unittest discover -s code
time python3 code/main.py
python3 code/evaluation/main.py
python3 code/evaluation/run_report.py --markdown
python3 code/main.py --offline --output code/.planner/replay.csv --traces code/.planner/replay
cmp output.csv code/.planner/replay.csv
```

### Scored results

The default command took **12m 37.386s** on 12 December 2026. The peak was **107 Ember attempts in a rolling 60 seconds**, including retries. There are 500 traces for each of the planner, writer and runner. All 500 rows passed the contract validator. The scored writer audit found zero unmatched numeric references or IDs. Run `python3 code/evaluation/writer_report.py scored output.csv code/.planner/runs/muse-ember-1.1,gemini-3.5-flash-lite,gemini-3.1-flash-lite,openai_gpt-oss-120b` to repeat it. The offline replay matched byte for byte, including the four checked rows, after additional spec checks for omitted bundle legs and market caps. SHA-256 was `3401cdc530cef283e75192f0fe19fd9277266b0efe6893cdba294d498144ba86`. All 34 unit tests passed.

- 498 rows funded placements. Only case_429 ($140) and case_470 ($135) held the entire budget. 142 rows had a positive balance including those two.
- 146 rows contained comparisons (96 analyzed entries, 88 proposed entries), 123 contained creative recommendations, 88 contained both and 181 contained either.
- Planner had 10 repair attempts and one default-spec fallback. Writer had 50 repair attempts and one template fallback. Runner had zero fallbacks.
- **Review case_433** for signed test pricing, timing and inventory. Its planner exhausted the chain after duplicate or missing test fields and invalid provider outputs. The last provider returned HTTP 403. Its writer recommends Accelerated, but test feasibility did not receive the solver's pricing check. **Review case_516** for placement approval and creative visibility. Its first draft failed numeric checks, and its repair omitted the funded ad. The template gives spend and balance only. In case_127 two Ember writer timeouts led to a Gemini response with invalid array fields, then a successful Ember repair.
- These checks cover structure, numeric references and reproducibility. No scored gold was supplied. Creative reasoning, causal claims and complete answers to subquestions still need semantic evaluation. No submission archive or upload was made.

### Usage and family breakdown

There were **999 live attempts**. 996 returned usage and three had no reported usage (two timeouts and one HTTP 403). Reported live usage was **2,889,872 input + 5,619,735 output = 8,509,607 tokens**. Failed attempts have unknown usage. The 66 cached responses contributed 559,173 previously recorded tokens and no new calls. Including those responses and all repairs, the final chains used **1,062 responses** and **3,090,398 input + 5,978,382 output = 9,068,780 tokens**. Planner accounted for 512 responses and 4,107,901 tokens, writer for 550 and 4,960,879. These totals exclude separate development and replay commands.

[Run report](../evaluation/run_report.py) verifies that the [27 main tasks](exploration.md#3-what-the-500-requests-ask) partition the scored requests exactly once. Valid counts are rows passing the contract. Held means no allocations. Comparisons and creative count rows with nonempty arrays. P and W mean planner and writer. Case seconds sum concurrent case durations including queueing at the provider limiter. They overlap across workers and cannot be added to recover elapsed wall time. In the usage table, responses and token totals include cache hits. Live columns exclude them. Only attempted or cached stage/model combinations appear.

| Family | Valid | Held | Comparisons | Creative | P repairs / fallback | W repairs / fallback | Runner fallback | Case s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All | 500 | 2 | 146 | 123 | 10 / 1 | 50 / 1 | 0 | 33,221.46 |
| Delivery efficiency | 44 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 2,589.57 |
| Evidence minimum | 40 | 0 | 0 | 0 | 0 / 0 | 2 / 0 | 0 | 2,552.49 |
| Historical benchmark | 38 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 2,168.66 |
| Creative ranking | 36 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 1,752.90 |
| Attribution by market | 34 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 2,613.74 |
| Operating capacity | 34 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 2,052.87 |
| Causal attribution | 30 | 0 | 30 | 0 | 0 / 0 | 10 / 0 | 0 | 1,980.30 |
| Zero versus pending | 20 | 0 | 2 | 2 | 0 / 0 | 1 / 0 | 0 | 1,461.37 |
| Placement review | 20 | 0 | 0 | 14 | 0 / 0 | 2 / 1 | 0 | 1,444.88 |
| A/B transfer | 18 | 0 | 18 | 9 | 0 / 0 | 0 / 0 | 0 | 1,068.24 |
| Two-market rollout | 16 | 0 | 4 | 4 | 0 / 0 | 0 / 0 | 0 | 1,255.03 |
| Funnel discrepancy | 12 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 532.08 |
| Named peer | 19 | 0 | 7 | 19 | 0 / 0 | 4 / 0 | 0 | 1,367.86 |
| Shared cap | 18 | 0 | 16 | 13 | 0 / 0 | 14 / 0 | 0 | 1,650.42 |
| Creative, completed test and redesign | 30 | 0 | 30 | 30 | 1 / 0 | 7 / 0 | 0 | 2,996.36 |
| Incentivized reservation | 10 | 1 | 0 | 0 | 0 / 0 | 1 / 0 | 0 | 348.19 |
| Inline test quote | 14 | 0 | 14 | 12 | 1 / 0 | 1 / 0 | 0 | 1,421.61 |
| Signed test quote | 6 | 0 | 6 | 5 | 6 / 1 | 2 / 0 | 0 | 755.61 |
| Signed product values | 6 | 0 | 0 | 0 | 0 / 0 | 1 / 0 | 0 | 228.92 |
| Fixed volume projection | 10 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 384.99 |
| Portfolio forecast | 2 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 0.04 |
| Assignment and rollout audit | 14 | 0 | 14 | 5 | 1 / 0 | 3 / 0 | 0 | 1,315.62 |
| Reporting audit | 12 | 1 | 0 | 0 | 0 / 0 | 0 / 0 | 0 | 447.75 |
| Asset and destination approval | 12 | 0 | 1 | 9 | 1 / 0 | 1 / 0 | 0 | 771.66 |
| New peer-inspired brief | 1 | 0 | 0 | 1 | 0 / 0 | 0 / 0 | 0 | 0.02 |
| Language attribution | 2 | 0 | 2 | 0 | 0 / 0 | 0 / 0 | 0 | 60.23 |
| Bounded audit | 2 | 0 | 2 | 0 | 0 / 0 | 1 / 0 | 0 | 0.04 |

| Family | Stage / model | Responses | Cached | Live attempts | Errors | Input | Output | Total | Live input | Live output |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| All | planner/gemini-3.1-flash-lite | 2 | 0 | 2 | 0 | 9,503 | 1,121 | 10,624 | 9,503 | 1,121 |
| All | planner/gemini-3.5-flash-lite | 2 | 0 | 2 | 0 | 9,482 | 1,094 | 10,576 | 9,482 | 1,094 |
| All | planner/muse-ember-1.1 | 508 | 32 | 476 | 0 | 1,885,531 | 2,201,170 | 4,086,701 | 1,760,952 | 2,073,772 |
| All | planner/openai/gpt-oss-120b | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| All | writer/gemini-3.5-flash-lite | 1 | 0 | 1 | 0 | 3,561 | 573 | 4,134 | 3,561 | 573 |
| All | writer/muse-ember-1.1 | 549 | 34 | 517 | 2 | 1,182,321 | 3,774,424 | 4,956,745 | 1,106,374 | 3,543,175 |
| Delivery efficiency | planner/muse-ember-1.1 | 44 | 1 | 43 | 0 | 176,015 | 222,176 | 398,191 | 172,801 | 218,724 |
| Delivery efficiency | writer/muse-ember-1.1 | 44 | 1 | 43 | 0 | 89,500 | 221,490 | 310,990 | 87,627 | 216,623 |
| Evidence minimum | planner/muse-ember-1.1 | 40 | 1 | 39 | 0 | 124,970 | 146,788 | 271,758 | 120,927 | 142,812 |
| Evidence minimum | writer/muse-ember-1.1 | 42 | 1 | 41 | 0 | 75,661 | 300,711 | 376,372 | 73,721 | 293,344 |
| Historical benchmark | planner/muse-ember-1.1 | 38 | 1 | 37 | 0 | 120,855 | 189,325 | 310,180 | 117,896 | 183,320 |
| Historical benchmark | writer/muse-ember-1.1 | 38 | 1 | 37 | 0 | 72,903 | 194,631 | 267,534 | 71,279 | 189,568 |
| Creative ranking | planner/muse-ember-1.1 | 36 | 1 | 35 | 0 | 118,437 | 128,713 | 247,150 | 115,790 | 126,006 |
| Creative ranking | writer/muse-ember-1.1 | 36 | 1 | 35 | 0 | 62,737 | 181,301 | 244,038 | 61,028 | 176,748 |
| Attribution by market | planner/muse-ember-1.1 | 34 | 1 | 33 | 0 | 129,461 | 263,750 | 393,211 | 126,561 | 257,782 |
| Attribution by market | writer/muse-ember-1.1 | 34 | 1 | 33 | 0 | 75,294 | 180,275 | 255,569 | 73,188 | 175,095 |
| Operating capacity | planner/muse-ember-1.1 | 34 | 1 | 33 | 0 | 112,857 | 110,784 | 223,641 | 109,965 | 108,510 |
| Operating capacity | writer/muse-ember-1.1 | 34 | 1 | 33 | 0 | 61,908 | 248,004 | 309,912 | 60,154 | 240,215 |
| Causal attribution | planner/muse-ember-1.1 | 30 | 1 | 29 | 0 | 114,136 | 106,990 | 221,126 | 109,435 | 104,646 |
| Causal attribution | writer/muse-ember-1.1 | 40 | 1 | 39 | 0 | 95,553 | 235,153 | 330,706 | 93,258 | 230,465 |
| Zero versus pending | planner/muse-ember-1.1 | 20 | 1 | 19 | 0 | 73,921 | 66,697 | 140,618 | 70,928 | 63,674 |
| Zero versus pending | writer/muse-ember-1.1 | 21 | 1 | 20 | 0 | 37,502 | 195,103 | 232,605 | 35,863 | 180,951 |
| Placement review | planner/muse-ember-1.1 | 20 | 1 | 19 | 0 | 57,506 | 83,283 | 140,789 | 54,725 | 80,712 |
| Placement review | writer/muse-ember-1.1 | 22 | 1 | 21 | 0 | 38,220 | 180,998 | 219,218 | 36,387 | 169,254 |
| A/B transfer | planner/muse-ember-1.1 | 18 | 1 | 17 | 0 | 63,862 | 58,192 | 122,054 | 60,865 | 53,793 |
| A/B transfer | writer/muse-ember-1.1 | 18 | 1 | 17 | 0 | 42,153 | 131,825 | 173,978 | 40,040 | 126,036 |
| Two-market rollout | planner/muse-ember-1.1 | 16 | 1 | 15 | 0 | 55,426 | 87,058 | 142,484 | 52,273 | 83,940 |
| Two-market rollout | writer/muse-ember-1.1 | 16 | 1 | 15 | 0 | 39,212 | 137,888 | 177,100 | 36,819 | 131,205 |
| Funnel discrepancy | planner/muse-ember-1.1 | 12 | 1 | 11 | 0 | 36,545 | 30,293 | 66,838 | 33,945 | 26,850 |
| Funnel discrepancy | writer/muse-ember-1.1 | 12 | 1 | 11 | 0 | 21,327 | 73,221 | 94,548 | 19,893 | 65,877 |
| Named peer | planner/muse-ember-1.1 | 19 | 1 | 18 | 0 | 88,489 | 70,937 | 159,426 | 84,241 | 68,990 |
| Named peer | writer/muse-ember-1.1 | 23 | 2 | 21 | 0 | 60,048 | 176,554 | 236,602 | 55,145 | 164,429 |
| Shared cap | planner/muse-ember-1.1 | 18 | 1 | 17 | 0 | 61,535 | 78,906 | 140,441 | 58,550 | 74,783 |
| Shared cap | writer/muse-ember-1.1 | 32 | 1 | 31 | 0 | 73,194 | 224,343 | 297,537 | 71,235 | 211,259 |
| Creative, completed test and redesign | planner/muse-ember-1.1 | 31 | 1 | 30 | 0 | 156,834 | 92,974 | 249,808 | 150,283 | 89,071 |
| Creative, completed test and redesign | writer/gemini-3.5-flash-lite | 1 | 0 | 1 | 0 | 3,561 | 573 | 4,134 | 3,561 | 573 |
| Creative, completed test and redesign | writer/muse-ember-1.1 | 36 | 1 | 37 | 2 | 108,841 | 400,166 | 509,007 | 105,881 | 385,817 |
| Incentivized reservation | planner/muse-ember-1.1 | 10 | 2 | 8 | 0 | 37,502 | 25,628 | 63,130 | 28,792 | 21,035 |
| Incentivized reservation | writer/muse-ember-1.1 | 11 | 2 | 9 | 0 | 22,753 | 53,671 | 76,424 | 18,881 | 42,663 |
| Inline test quote | planner/muse-ember-1.1 | 15 | 2 | 13 | 0 | 53,599 | 107,266 | 160,865 | 47,856 | 94,731 |
| Inline test quote | writer/muse-ember-1.1 | 15 | 1 | 14 | 0 | 33,958 | 155,878 | 189,836 | 31,967 | 144,838 |
| Signed test quote | planner/gemini-3.1-flash-lite | 2 | 0 | 2 | 0 | 9,503 | 1,121 | 10,624 | 9,503 | 1,121 |
| Signed test quote | planner/gemini-3.5-flash-lite | 2 | 0 | 2 | 0 | 9,482 | 1,094 | 10,576 | 9,482 | 1,094 |
| Signed test quote | planner/muse-ember-1.1 | 10 | 1 | 9 | 0 | 40,830 | 77,253 | 118,083 | 37,623 | 67,669 |
| Signed test quote | planner/openai/gpt-oss-120b | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Signed test quote | writer/muse-ember-1.1 | 8 | 1 | 7 | 0 | 18,145 | 71,493 | 89,638 | 15,905 | 61,282 |
| Signed product values | planner/muse-ember-1.1 | 6 | 1 | 5 | 0 | 17,504 | 18,390 | 35,894 | 13,596 | 16,251 |
| Signed product values | writer/muse-ember-1.1 | 7 | 1 | 6 | 0 | 13,160 | 28,404 | 41,564 | 11,342 | 24,620 |
| Fixed volume projection | planner/muse-ember-1.1 | 10 | 1 | 9 | 0 | 41,769 | 35,356 | 77,125 | 37,088 | 30,575 |
| Fixed volume projection | writer/muse-ember-1.1 | 10 | 1 | 9 | 0 | 19,318 | 43,171 | 62,489 | 17,188 | 38,277 |
| Portfolio forecast | planner/muse-ember-1.1 | 2 | 2 | 0 | 0 | 10,015 | 8,543 | 18,558 | 0 | 0 |
| Portfolio forecast | writer/muse-ember-1.1 | 2 | 2 | 0 | 0 | 6,109 | 7,597 | 13,706 | 0 | 0 |
| Assignment and rollout audit | planner/muse-ember-1.1 | 15 | 1 | 14 | 0 | 64,073 | 84,049 | 148,122 | 60,265 | 80,429 |
| Assignment and rollout audit | writer/muse-ember-1.1 | 17 | 2 | 15 | 0 | 48,688 | 145,843 | 194,531 | 42,215 | 132,624 |
| Reporting audit | planner/muse-ember-1.1 | 12 | 2 | 10 | 0 | 45,222 | 36,308 | 81,530 | 37,530 | 31,033 |
| Reporting audit | writer/muse-ember-1.1 | 12 | 2 | 10 | 0 | 22,064 | 61,658 | 83,722 | 18,586 | 49,283 |
| Asset and destination approval | planner/muse-ember-1.1 | 13 | 1 | 12 | 0 | 56,196 | 46,929 | 103,125 | 53,050 | 43,447 |
| Asset and destination approval | writer/muse-ember-1.1 | 13 | 1 | 12 | 0 | 28,246 | 91,238 | 119,484 | 26,467 | 86,363 |
| New peer-inspired brief | planner/muse-ember-1.1 | 1 | 1 | 0 | 0 | 4,702 | 4,310 | 9,012 | 0 | 0 |
| New peer-inspired brief | writer/muse-ember-1.1 | 1 | 1 | 0 | 0 | 2,590 | 5,580 | 8,170 | 0 | 0 |
| Language attribution | planner/muse-ember-1.1 | 2 | 1 | 1 | 0 | 11,912 | 9,527 | 21,439 | 5,967 | 4,989 |
| Language attribution | writer/muse-ember-1.1 | 2 | 1 | 1 | 0 | 4,570 | 11,490 | 16,060 | 2,305 | 6,339 |
| Bounded audit | planner/muse-ember-1.1 | 2 | 2 | 0 | 0 | 11,358 | 10,745 | 22,103 | 0 | 0 |
| Bounded audit | writer/muse-ember-1.1 | 3 | 3 | 0 | 0 | 8,667 | 16,738 | 25,405 | 0 | 0 |

## Recall fixes and independent evaluation

### 12–13 December 2026

**Settlement.** The [snapshot selector](../spec.py) recognizes one settled matching outcome after earlier open notices for the same delivery and event, using the inclusive cutoff. Multiple competing measured definitions still require a planner selection. [Planner compilation](../planner.py) enforces the reconciliation even if a model picks an earlier pending version. [The writer](../writer.py) removes superseded notices from pending dates and distinguishes a settled count of zero from unavailable cost per outcome. It requires a creative edit and a proposed test for the named ad when the settled-zero condition holds. Pending counts cannot activate the test. Neither proposals nor judge verdicts can change the budget.

In case_55, outcome-report_1661 was visible on August 19. Its final zero replaced the open qualification notice outcome-report_1660. The proposal is now present. Of 20 conditional questions, **10/10 settled zeros** now receive a proposed test and creative recommendation, up from 2/10. **0/10 pending cohorts** receive a test. Removing stale notices also refreshed the writer on 20 reconciled positive counts. Across the 30 reconciliations, no funding or decision metrics changed.

**Named records.** After citation pruning, the writer retains each explicit record ID present in the cutoff source map once. The 57 questions naming a delivery went from 53 to 57 with all named deliveries cited. Missing references restored were delivery_2176 in case_314, delivery_2180 in case_325, delivery_2207 in case_364 and delivery_2352 in case_606. The same rule covers named ads. All 46 questions naming an ad now cite the named ads, up from five. Eight gained them through the newly requested creative tests, and 33 gained them through the citation rule alone.

**Rerun.** Compared with the previous scored CSV, 68 rows changed. Thirty were reconciliations, 37 were citation-only changes (four deliveries and 33 ads), and case_127 used Ember after the previous timeouts instead of the former backup chain. All 500 allocation arrays, balances and decision metric arrays were byte-identical to the previous run. The new output replayed byte-identically offline. Its SHA-256 is `80da1c6edcad6cf57f97c69d1e8aa8876b0783611f4a3d5f58e3a65d4a532fa5`.

The default generation took 75.465 seconds. Ember peaked at 37 live starts in a rolling minute. The planner used 10 repairs and one fallback (case_433), the writer 56 repairs and one template (case_516), and the runner zero fallbacks. The two held rows remain case_429 and case_470. There are now 154 rows with comparisons, 131 with creative and 96 with both, with 96 analyzed and 96 proposed comparisons. Contract validation passed on all 500. The numeric export audit found no unmatched numbers or IDs. All 37 samples still matched the worked allocations, balances and 270 metric pairs. The [usage report](../evaluation/usage_report.md) distinguishes fresh network attempts, cached response chains, prior media indexing, sample calibration and scored judge usage.

### Evaluator and reproduction

[Evaluation](../evaluation/evaluate.py) checks the contract, cutoff and sources, active limits, budget, allocations, metric arithmetic and number grounding first. The saved decision spec permits replay from visible records. A separate calculation checks placement metrics without using solver results. Gemini receives each answer individually with its question, brief, linked evidence, assignments, limits and media observations. The judge never receives a worked answer alongside a generated one or any tool for modifying the CSV. The response schema requires an explicit PASS or FLAG and reason for each of evidence, reasoning and decision. Seven preliminary worked rows exposed unreliable free-text status prefixes, so the final calibration used structured status enums on all 37 pairs.

Run the following from the repository root after generation. Preserve the original traces before re-running generation if the original live usage and timings matter. Evaluation reuses a verdict only for the same input hash. `--dry` performs deterministic checks only. `--offline` allows cache-only evaluation. [Reporting](../evaluation/reports.py) verifies every input signature, check result and response count before writing the two Markdown files.

```sh
python3 code/main.py --samples --output code/.planner/p7/samples.csv --traces code/.planner/p7/samples
python3 code/evaluation/main.py --samples code/.planner/p7/samples.csv
python3 code/evaluation/main.py
python3 code/evaluation/evaluate.py all
python3 code/evaluation/reports.py
python3 -m unittest discover -s code
```

Both sample sets were judged with Gemini 3.5 Flash-Lite. There were 0/37 worked-answer false alarms and 0/37 generated-answer flags. No overall or axis verdict differed. After 323 scored answers, the primary judge reached its daily quota. Gemini 3.1 Flash-Lite handled the remaining requests. The paired sample result does not measure the backup judge or the false-negative rate. Transient transport errors are counted separately from usable responses.

### Findings

**432 PASS and 68 FLAG.** [The evaluation report](../evaluation/evaluation.md#scored-verdicts) lists every flagged ID and one verdict per scored row. Gemini issued 61 flags (20 evidence, 34 reasoning and 61 decision, overlapping). The primary model flagged 25 of 323, the backup 36 of 177. Different case mixes and quota-based switching preclude a direct quality comparison. There were 505 scored transport attempts, including three HTTP 503s and two HTTP 429s, yielding one structured verdict per scored case.

The contract, cutoff, eligibility, cap, balance, recomputed metric, citation and numeric checks passed on every row. During review, a new deterministic check found 13 cases whose opening recommendation explicitly names an unfunded ad. Replaying checks offline against the same inputs added seven flags beyond the judge's 61. This check detects a specific form of contradiction. It cannot establish that every other rationale matches every allocation. Prioritize cases 61, 64, 157, 236, 237, 241, 246, 249, 267, 304, 326, 407 and 452 for a future review of placement approval, tie-breaking and narrative consistency. The evaluated CSV remains unchanged.

Treat flags as review candidates. Case_70 funds ad_92, while the judge applies ad_93's cap. Case_643 correctly holds ad_191 out because the worst case fails and allocates $140 to ad_107. The judge flags the failed alternative despite its explicit rejection. Several other flags confuse historical delivery spend with new rollout commitments. Conversely, the judge passed case_433 even though planner pricing validation fell back, so the signed slot feasibility still warrants review. Case_516 was flagged for missing creative information. No judge response has been used to change an allocation or edit a CSV cell.

**Usage.** The final generation chains used 9,019,977 reported tokens, estimated at $2.295818 at regular list rates. The scored judge used 1,870,539 tokens, estimated at $0.680199. Combined usage was 10,890,516 tokens or 21,781.03 per scored request, $2.976017 total or $0.00595203 per request. Of this total, live generation and judging accounted for 2,166,692 tokens ($0.763462 list equivalent). Calibration and prior indexing are itemized separately. All 40 unit tests passed.

## Creative approvals and quoted routing

### 13 December 2026

**Result.** The [full diff](allocation-diff.md) compares the previous 500-row export with SHA-256 `1642ef56aa9be49c163ac955dcc464b8ee4997dac095477bbcf0e8fb36b9b779`. Of 500 rows, **436 are identical, 34 changed allocation and 30 changed only answer fields**. All 500 decision metric arrays are identical. The seven balance increases total $410. The final scored CSV replayed byte for byte offline.

| Review group | Cases inspected | Allocations changed |
|---|---:|---:|
| Placement review | 20 | 10 |
| Asset and destination approval | 12 | 8 |
| Creative, completed test and redesign | 30 | 15 |
| Locked storefront in the rollout audits | 1 | 1 |

The [candidate ledger](creative-audit.md) records 257 checked excerpts across 129 scored requests, including some generic clearances for which the planner found no creative exclusion. All 13 previously flagged openings now fund the approved candidate. Case_61 buys ad_64 for $140, case_326 buys ad_61 for $135 and case_101 buys ad_102 for $135. Case_513 holds $135 because the approved two-drink image fails the cancellation ceiling. Case_639 holds $150 because neither full image passes the address restriction. Case_638 can use the signed crop. The other five balance changes follow the remaining approved ad's price ceiling. Case_614 keeps the approved $116 reservation and drops the $19 spillover. Cases 429 and 470 still hold in full.

**Planning.** [Request interpretation](../intent.py) returns a quoted mode, optional quoted settled-zero rule with an eligible ad ID and optional creative requirement from the request or an active signed note. A proposed audit must quote the denominator of a visible pending secondary cohort. The typed mode selects the existing economic schema. The writer uses the typed rule and settled metrics. All 20 conditional targets were recovered. Ten final zeros get a follow-up and ten pending cohorts do not. There are 496 standard plans, two portfolios and two bounded audits. The remaining literal matching handles provenance, record retrieval and numeric terms such as a dated shared ceiling. It does not select the plan mode or conditional test.

When an approval applies, a separate planner assessment sees the candidates without outcome rankings. [Validation](../spec.py) requires exactly one pass or fail per eligible ad and a literal quote bound to that ad's copy, button, indexed image observation or served video segment. The [solver](../solver.py) excludes rejected placements before ranking and applies the same restrictions to portfolio combinations. A limit specific to a market stays local to that market. A missing or invalid approval assessment after retries holds funds. Quotation verifies provenance, while the semantic decision remains fallible. This iteration included four manual descriptions. The next iteration removed them and regenerated the evidence ledger. The dataset was left intact.

**Control replay.** With creative exclusions disabled, the new planner reproduced every economic field, allocation, balance, decision metric and initial writer request hash. A separate replay used the writer from `9fc342c` with the new typed conditional decision and the previous response cache, before the new answer checks. It reproduced the full previous CSV byte for byte, SHA-256 `80da1c6edcad6cf57f97c69d1e8aa8876b0783611f4a3d5f58e3a65d4a532fa5`. The [comparison script](../evaluation/change_report.py) takes the prior CSV and prior trace directory. It verifies the economic replay and first writer request hashes and generates the two diff tables.

**Answer repairs.** The [55 original judge-only flags](judge-triage.md) include nine real problems and 46 false alarms. Of the nine, four involved approvals, four promised excess spend and one omitted a comparison. Across the entire batch the writer corrected or clarified 16 partial commitments and supplied 14 missing proposed comparisons without changing allocations. The planner quotes both the draft hypothesis and the request for a comparison in multi-market plans. The expanded contradiction check caught 28 baseline rows including “Place ad_102 today” and none after regeneration. It checks explicit recommendations and commitments, without claiming to understand every possible paraphrase.

**Evaluation.** [Verdicts](../evaluation/evaluation.md) moved from 432 PASS and 68 FLAG to **443 PASS and 57 FLAG**. All 500 deterministic checks passed. Judge axis flags were 21 evidence, 34 reasoning and 57 decision, overlapping. The 436 unchanged rows reused the original verdicts. The 64 changed inputs were evaluated with Gemini 3.1 Flash-Lite while 3.5 was quota-limited. The final evaluator replay reused intermediate judgments only on exact input signature matches. Groq openai/gpt-oss-120b follows 3.1 on transport failure or malformed verdict. A mock verified failover. The live Groq probe returned HTTP 403 and no Groq verdict was needed. The [usage report](../evaluation/usage_report.md) includes the original usage of cached responses, with live counts for the final export and evaluation only. Earlier cache population, including development calls, is outside those live counts.

Both sample sets received 37 PASS and zero FLAG. The generated samples matched 37/37 allocations and balances and 270 metric pairs. There were 47 passing offline tests. The scored run retained one pre-existing economic planner fallback on case_433 after failed validation of signed pricing. Its test feasibility still lacks a solver-verified price. No writer or runner fallback occurred. Scored gold is unavailable.

Run from the repository root with the populated caches. For live misses omit `--offline`. Use `--skip-gemini-primary` for generation and `--skip-primary` for evaluation while the Gemini 3.5 daily quota is exhausted.

```sh
python3 code/main.py --offline --samples --output code/.planner/p7/samples.csv --traces code/.planner/p7/samples
python3 code/evaluation/main.py --samples code/.planner/p7/samples.csv
python3 code/main.py --offline
python3 code/evaluation/main.py
python3 code/evaluation/evaluate.py all --offline
python3 code/evaluation/reports.py
python3 -m unittest discover -s code
```

## On-demand inspection and signed slots

### 13 December 2026

The [comparison](inspection-diff.md) covers all 500 scored requests against the preceding export. **Two funding decisions changed.** Another 105 rows changed answer fields alone. All decision metrics remained identical and 393 complete rows were unchanged. The new holds increased the unallocated sum by $285. There is no scored gold.

| Case | Earlier → current | Evidence and uncertainty |
|---|---|---|
| 132 | ad_09 $125 → hold $125 | Ember described two centered watches at about 80% of frame width and 35% of height. The review judged this a wider shot. The buyer gives no numerical threshold for a close-up. That interpretation is debatable. |
| 456 | ad_194 $160 → hold $160 | In the 9,147–10,789 ms window Ember could clearly read “Quick Share” outside the phone. It tentatively identified a popup on the phone and reported low legibility. The review required a readable label on the device. Sampling and scaling may hide small text. |

Three other approvals changed without changing spend. In 52 the permitted crop applied to both captions. In 138 the booth clearance was market-specific. In 380 the traffic share came from the audit, so missing poster imagery could not establish a failing rate. The [comparison table](inspection-diff.md#changed-allocations-clearances-signed-tests-and-requested-cases) also includes the five requested cases, all unchanged in funding, with the actual tool answers.

**Retrieval.** Removed the manual file and conditional instructions. The original generated media index remains. During [creative review](../intent.py) the model selects zero to two concrete questions using the current clearance, candidate evidence and shared-asset aliases. [Inspection](../inspection.py) resolves eligible aliases, checks the content hash and sends the JPEG or up to five timestamped frames sampled within the requested half-open interval to muse-ember-1.1. The provider cache keys include the question and actual encoded visual input. A second assessment checks a proposed rejection of every candidate, using the same evidence. No approval is forced. A planner correcting a plan can request a full visible campaign brief, nested delivery or comparison record within the same two-call budget. The current packet already supplies these records in full or flattened form. No scored plan needed an additional record lookup.

Of 129 scored creative reviews, 106 used inspection. There were 19 single-call and 87 two-call cases, with **193 inspections** in total (106 stills and 87 video windows). Each planner trace records the arguments, digest, aliases, sampled times when applicable, response keys and answer under `tools`. Provider responses are under `calls`. The [ledger](creative-audit.md#visual-tool-calls) is generated from these traces. The writer includes each answer in the ad's evidence reference. Exact quoted OCR numbers are confined to those citations. Evaluation checks the source hash, saved answer, raw model response, tool budget and citations. These checks cannot establish the accuracy of a visual interpretation.

**Fixed-total test inventory.** [Signed slot parsing](../slots.py) recognizes the mutually exclusive total-price format in active notes. It reads the calendar and each option's price, minimum, unique roster and daily throughput. It supersedes a flat per-arm extraction for this format. The solver uses full delivery days plus reporting days and ranks feasible options by capacity through the deadline. The writer checks each named option's result date. The parser depends on the published wording pattern and assumes the start month and day fall in the cutoff year.

| Case | Rollout and balance | Signed test result |
|---|---|---|
| 433 | ad_24 $110, hold $30 | ad-limit_698. Standard costs $28 total and settles February 26. Accelerated costs $22 total, has 17 available per arm and delivers the required 16 on time for February 25. Proposal only. |
| 459 | ad_24 $110, hold $30 | ad-limit_701. The old $56 estimate doubled the Standard total. Standard misses February 25 and Accelerated has only 13 of the required 16 per arm. Neither qualifies. |

**Checks.** All 37 sample allocations and balances and 270 metric pairs matched. The scored contract passed 500/500 with zero planner, writer or runner fallbacks. The contradiction checks found zero violations. All 103 cases with named sources cited them. All ten settled zeros received a proposed test and creative edit, and none of the ten pending cases received a test. Offline generation reproduced the scored CSV byte for byte, SHA-256 `5b35c221bb80446b41388448a2a310934b7ace6bf4608d53d6d6078303c57e04`.

Use the reproduction commands above with the populated cache, or omit `--offline` for live acquisition. Video inspection needs ffmpeg. To regenerate the comparison from this checkout, run the following after generation. The previous export and traces are local ignored artifacts.

```sh
python3 code/evaluation/inspection_report.py code/.planner/p9/before.csv code/.planner/p9/before
```

**Evaluation and cost.** All 51 offline tests passed. Both sample sets received 37 PASS. Scored verdicts remained at 443 PASS and 57 FLAG, with ten cases moving each way. The judge flagged 456 and 639 even though its reasons agree with withholding spend. Those flags remain in the [report](../evaluation/evaluation.md). The [seven-stage accounting](../evaluation/usage_report.md) counts 14,723,748 generation and judge tokens ($4.049208 list equivalent), including 921,884 inspection tokens ($0.277232). With the prior index counted once the total is 14,956,193 tokens ($4.107529). The final generator ran from cache after live acquisition. Its zero live attempts exclude the earlier work of populating the cache. Judge reuse requires an exact input signature. Costs are estimates, not invoices.

## Native frames and quoted inventory

### 13 December 2026

**Result.** The [diff against 4d5bfa7](native-frame-diff.md) shows 68 changed rows and 432 identical rows. Only two allocations changed. They release $285 from the prior holds. All 500 decision metric arrays are unchanged.

| Case | Previous → current | Basis |
|---|---|---|
| 132 | Hold $125 → ad_09 $125 | The still shows two detailed watches with a screen and sensor occupying much of the frame. The alternative shows headphones. The placement identifies the Apple Watch product shot and sets no crop percentage. The inspector's description of the framing remains in the trace. |
| 456 | Hold $160 → ad_194 $160 | The played 9,147–10,789 ms window shows a Quick Share popup on the device and the large caption above it. The uncertainty concerns smaller text. The other cut ends before the cue. |
| 138 | Unchanged at ad_21 $58 and ad_23 $77, hold $46 | The review now marks the illustrated cut as failing the Greater London booth clearance. That restriction is local to the London placement. The West Midlands allocation remains eligible. |

**Visual evidence.** The old frame helper fit each frame to 512 pixels and encoded JPEG. The Fold8 source is 360×450, so this enlarged the frame. The [decoder](../media_index.py) now exports lossless PNG at the source dimensions. [Sampling](../inspection.py) keeps up to five times in the half-open window, including the whole second nearest the midpoint when inside it. The Fold8 trace records 9,147, 9,475, 9,803, 10,000 and 10,460 ms. Full resolution preserves the source detail but cannot resolve text that was already blurred in the original. The [ledger](creative-audit.md#visual-tool-calls) includes all 193 inspections, 87 of them video windows. The two-call cap is unchanged.

**Creative coverage.** Placement selection checks for a clear mismatch and respects explicitly stated framing and playback restrictions. The writer requires a grounded creative entry for requests to retain a visible cue and checks the target against funded ads. Generic copy labels use the actual cited wording. All nine missing recommendations returned. Four additional cases gained one and none lost one.

| Case | Ad | Cue |
|---|---|---|
| 132 | ad_09 | Apple Watch screen and sensor |
| 171 | ad_68 | Weekend retailer availability for the multipack |
| 257 | ad_63 | Introducing Battle Royale artwork |
| 267 | ad_47 | Infrastructure team cost and capacity sizing message |
| 536 | ad_204 | Purple Payment Links title card |
| 572 | ad_131 | Sandbox walkthrough from draft to published |
| 595 | ad_71 | Panchvati, Nashik wording and parlour storefront |
| 610 | ad_123 | Blue open-ear earbuds and product wording |
| 625 | ad_76 | Renault Kangoo E-Tech Electric trim lettering |

**Inventory.** For priced tests with multiple monetary values in an active note, the [planner](../planner.py) extracts alternatives as typed records. Each contains the signed source ID, option name and excerpt, and separate quotations for total price, minimum, roster, daily rate, start and reporting lag. Validation checks current-source membership, containment within the option or shared note, numeric and date agreement, distinct names and positive delivery rates. The deadline comes from the request. Quotations establish provenance. The model still interprets which quantity represents each commercial term. Ordinary per-arm plus setup pricing retains the existing path. [Slot comparison](../slots.py) performs only calendar, inventory, budget and ranking arithmetic.

All columns for 433 and 459 match the previous export byte for byte, including the proposed tests. The planner traces include the typed inventory and raw planner responses. Both still fund ad_24 for $110 and hold $30. Accelerated qualifies in 433. In 459 it has 13 eligible users against a minimum of 16 per arm, and Standard misses the deadline.

**Reproduction.** The development pilot now takes a round-robin sample from the existing exploration families. It still selects 30 distinct requests. Historical pilot comparisons used the earlier cohort. The diff generator selects rows by changes, creative coverage and signed inventory. After the standard generation and evaluation commands above, run this command to rebuild the local comparison.

```sh
python3 code/evaluation/inspection_report.py code/.planner/p10/before.csv code/.planner/p10/before
```

**Validation.** The 37 generated samples matched all allocations, balances and 270 metric pairs. Both worked and generated samples received 37 PASS. All 500 scored rows passed deterministic validation. No planner, writer or runner fallback occurred. The contradiction check found zero violations. All 57 named-delivery and 46 named-ad requests retained their references. Ten settled zeros received a creative edit and test. None of the ten pending cohorts received a test. All 54 automated tests passed, including native frame dimensions, reworded inventory and tampered quotes.

The final scored CSV replayed byte for byte offline, SHA-256 `9ee768b4bbe0694b48b1089e387a13385715ec797cae468490715b8d4357d83b`. The final samples also replayed identically. An earlier development pass differed in the narrative fields of one sample as the model cache was populated. Reproduction depends on the saved cache.

The [judge](../evaluation/evaluation.md) returned 441 PASS and 59 FLAG, previously 443 and 57. Six flags cleared and eight were added. Cases 132, 456, 433 and 459 passed. Case 257 still has a flag about historical delivery spend, though the requested creative entry is present and the new allocation is within the request budget. No judge verdict changes the CSV. The [usage report](../evaluation/usage_report.md) counts 14,807,144 generation and judging tokens at $4.068313 list equivalent, including 952,590 inspection tokens. Prior indexing is separate.

## Submission replay

### 13 December 2026

**Today.** The [intent call](../intent.py) requires a nullable `keep_cue` field. A positive answer carries a verbatim request quote, checked before either creative review or writing. Both stages consume the same typed decision. The question-wording matcher was removed. No allocation or solver rules changed.

The historical response schema predates this field. During packaging we captured the previous routing decisions once as 54 verbatim question excerpts and 446 nulls, stored separately from unchanged raw replies in the planner traces. Offline generation binds these annotations to the original intent request hashes. It reruns validation, inspection, planning, solving and writing. The identity check covers this migration. It does not predict what a fresh classifier call will say.

**Package.** The clean staging directory contains the solution at its root. The 500 planner, 500 writer and 500 runner traces live in `replay/traces/`. Planner and writer records double as the response cache, with 2,165 distinct request hashes across 2,231 calls. The 500 signed-input judge records live in `replay/verdicts/`. The other 19 files cover source, embedded prompts, instructions, dependency declaration, media index and both required reports. The development workspace, dataset, credentials, generated CSV and archives are excluded. Generated replay artifacts stay local and ship in the archive.

**Measured.** After extraction into an empty directory and copying only the dataset, an environment containing only PATH and LANG ran the three README commands. Both the checkout replay and the extracted replay passed `cmp` against the original CSV, SHA-256 `9ee768b4bbe0694b48b1089e387a13385715ec797cae468490715b8d4357d83b`. All 500 plans and all 2,231 generation call records matched the packaged traces. All 55 tests passed, including rejection and repair of an invented cue quotation. The report totals remain those of the measured run. The offline verification added no provider usage.

| Check or workload | Result | List USD per scored request |
|---|---:|---:|
| Worked and generated sample reviews | 37/37 PASS each | — |
| Generated sample allocations and balances / metric pairs | 37/37 and 270/270 | — |
| Scored contract / deterministic flags / fallbacks | 500/500, 0, 0 | — |
| Scored judge | 441 PASS, 59 FLAG | — |
| Meta muse-ember-1.1 generation including 193 inspections | 12,886,260 tokens | $0.00679857 |
| Google gemini-3.1-flash-lite and gemini-3.5-flash-lite judging | 1,920,884 tokens | $0.00133806 |
| Generation and judging | 14,807,144 tokens, $4.068313 | $0.00813663 |
| Including one prior media index | 15,039,589 tokens, $4.126634 | $0.00825327 |

The ZIP contains 2,019 files, 2,112,595 bytes compressed including archive overhead. SHA-256 `9e6d8da5b3b599149aa69d030d8a514bcc4d532e83d59b61702ad504eadc2d4f`. CRC, file paths and scored ID coverage passed. Scanning decompressed entries for local key values, common token formats, bearer credentials, secret assignments and private-key headers found no matches.

**Not built.** No new live run, sample cache distribution or guarantee of live determinism. The Meta free period ends before December 15. Reproduction depends on the recorded replies and compatible FFmpeg frame encoding. Offline evaluation recomputes deterministic checks, verifies judge input hashes and reparses original replies. It cannot establish scored accuracy.

## Grounded recommendations

### 13 December 2026

**Today.** The [writer](../writer.py) builds both proposed arms from one funded control and one edit. A requested settled-zero experiment can use the named unfunded ad. If all money is held, the comparison is prospective. The frozen control text is quoted in evidence even for peer-inspired proposals. Copy edits check the target, literal excerpts and positioning claims. A missing line must be introduced as new wording. The writer receives all visible outcome and secondary reports for referenced deliveries. The evaluator checks explicit refusals to fund booked ads, proposed controls and settlement timing.

A video edit requires an exact asset and served interval in the [inspection evidence](creative-audit.md#visual-tool-calls). Inspection answers are quoted verbatim. The planner can use a spare tool slot to inspect an edit candidate or reread an uncertain display label before a full hold. A partial inspection cannot replace the evidence for the other cuts. Both tool calls remain inside the same two-call budget. Operational availability and audit floors stay with economic checks. Choosing a single quoted block is distinct from optimizing overlapping bundles.

**Fresh classification.** All 500 scored requests have raw model intent responses with a required nullable cue quote, validated on the question. The old migration was removed. Of the original 54 positives, 54 remained positive. Additions were 75, 103, 162, 188, 236, 237, 303, 320, 513, 614. Removals were none. The final total is 64. The original and new requests share the same model name. The final export reads the freshly populated cache, so the usage report counts the generation responses as cache hits. The changed schema and prompt create new request hashes.

**Diff from 8367f11.** The [case ledger](grounding-diff.md) compares all 500 rows. 500 changed, with zero changes to allocations, balances or decision metrics. Changed columns include 500 rationales, 498 evidence arrays, 162 creative arrays and 170 comparison arrays. Fifteen cases gained a creative entry and fifteen lost one. None of the removals involved a positive cue decision. The new CSV contains 147 creative recommendations, 96 completed comparisons and 105 proposals.

**Review findings.** The proposed controls for 153, 352 and 392 are ad_54, ad_28 and ad_25 respectively. The copy checks cover 119, 143, 207 and 495. The writer drops unverified reaction and cropping claims in 435 and 627 and uses the direct device inspection in 454. Peer outcomes for 601, 72 and 331 are 70, 154 and 44. In 429 both live-mode checks pass at 0/318 and 0/435. Neither first-attempt rate reaches 94%. In 355 the disjoint preassigned treatment batches pool to $3.55 per outcome versus $6.55 for control. The two signed poster experiments need one delivery day and two review days. Starting December 10 meets December 13 in 138. Starting December 11 misses it in 426.

**Measured.** The [usage report](../evaluation/usage_report.md) counts the response chains used for the final CSV and evaluation. Development retries that were superseded, earlier cache population and calibration are outside the scored totals. Both Gemini judges hit their daily quotas and Groq returned HTTP 403. This run uses separate Muse calls for generation and judgment. These verdicts cannot be compared directly with the previous Gemini totals.

| Check or workload | Result | List USD per scored request |
|---|---:|---:|
| Worked / generated sample reviews | 32/37 and 37/37 PASS | — |
| Generated sample allocations and balances / metric pairs | 37/37 and 270/270 | — |
| Scored contract / deterministic flags / fallbacks | 500/500, 0, 0 | — |
| Scored judge | 500 PASS, 0 FLAG | — |
| Meta muse-ember-1.1 generation including 201 inspections | 13,329,998 tokens | $0.00687297 |
| Meta muse-ember-1.1 judging | 3,301,267 tokens | $0.00138553 |
| Generation and judging | 16,631,265 tokens, $4.129254 | $0.00825851 |
| Including one prior media index | 16,863,710 tokens, $4.187574 | $0.00837515 |

**Reproduction.** CSV SHA-256 `861a26826dd967e1bbd197629c1e870ce7bdbda459c3710ee30081e264020c7a`. The [README](../README.md) includes the keyless scored command, evaluator, regression suite and sample scorer. The archive includes the tests, documentation, scored traces and recorded reviews alongside the source.

**Not built.** The quote and timing checks cannot establish the truth of every paraphrase. Sampled frames do not establish motion between samples. The judge shares a model with generation and can miss the same mistakes. No scored gold labels are available.

## Scope and visual evidence

### 13 December 2026 · generation only

**Decision.** Keep the generic reread of an uncertain display label. Remove the follow-up selected by device wording. In case 456 the first inspection and generic reread both leave the in-screen heading uncertain. The legible overlay is outside the screen. Neither served edit clears the requirement, so the solver holds all $160. The previous run booked ad_194 in scope_1303. This is an evidence threshold decision. It does not establish that the label is absent.

**Intent.** Every non-null extracted restriction gets a typed creative or operational classification with an exact source ID and quote. For a limit we use its whole notice because a heading can omit the artwork rule, as in 409. Mixed notices stay in creative review. Of 134 decisions, 104 were creative and 30 operational. All 11 previous keyword overrides were classified operational and all 11 complete CSV rows were byte-identical. The [case ledger](generation-diff.md) lists each one and the changed columns across 500 cases.

**Visual claims.** Cases 100 and 195 cite the indexed solo Salted Caramel opening on ad_128. The proposed test keeps it as control and shows both featured bars together in the challenger. The writer rejects detected visual additions that assume missing content. The wording check cannot catch every paraphrase. For intervals of at least ten seconds, eleven samples cover the start through the closing frames. Video citations explicitly describe samples. In 407 the inspection reports the Country Home Gift Set box at 29,666 ms. Sampling cannot prove an element never appears.

**Recommendations.** Cases 355 and 457 open with the funded ad and amount. The additional proposal in 457 compares the opening line under the cleared crop. Nine engagement-target requests have both named peer and client outbound-click reports. The writer cites both counts before discussing the goal. In 160 the peer and client counts are 1,539 and 900 (outcome-report_4307 and outcome-report_4306). In 384 they are 705 and 1,425 (outcome-report_4676 and outcome-report_4675).

**Measured against 478bc48.** 423 unchanged rows and 77 changed. Evidence changed in 77, rationale in 52, comparisons in 22 and creative recommendations in 21. Only 456 changed allocation and balance. All 500 decision metric arrays were unchanged. The output includes 96 completed comparisons and 106 proposals. Contract and deterministic checks passed on 500 cases with zero fallbacks. The [generation report](../evaluation/usage_report.md) covers 2,310 Muse responses, including 176 inspections. Estimated list cost is $3.464187 for 13,436,208 tokens. The final export used 25 live calls and 2,285 cache hits. Earlier development calls are excluded.

**Judge pending.** The [evaluation](../evaluation/evaluation.md) contains deterministic verdicts only. No judge was run or carried over. The previous 500 Muse verdicts apply only to the previous export. Reproduce the new CSV with the [offline command](../README.md#reproduce-outputcsv-offline). SHA-256 `f7c16e5ee6fd0c9e19d94a2ecd78c2b1ea4128e72e6e25ee144fa8fe41bc94d2`.

## Visual tests and zoom

### 13 December 2026 · generation and deterministic review

**Intent and target.** All 500 cases received a separate typed intent call for peer benchmarking, visible text, visual edits, ordinal variants and instructions. Positive fields quote the question or, for visible text, the applicable notice. The peer and screen-text wording triggers are gone. All 18 shared-cap tests use the second distinct client ad in mention order. The changed controls are ad_136 in 82 and 165, ad_140 in 221, and ad_132 in 495.

**Tests.** A visual draft requires a grounded edit of the inspected video in the creative and the varied arm. The planner distinguishes changing composition, placing a prompt and moving an actual demonstration. Where there is no delivery-level segment report, it cites the ad and the native source interval. Cases 320 and 328 tighten the framing of ad_118 at 00:00–00:00.4, preserving the activity. Cases 138 and 426 test earlier poster guidance over the ad_21 booth footage at 00:00–00:06.059. The former can settle on December 13 and the latter on December 14. Cases 533 and 618 move the inspected workflow footage of ad_42 at 00:09.147–00:10.789 to the opening. The [comparison ledger](visual-test-diff.md) shows the source windows, proposed edits, control IDs and all changed columns.

**Visual claims and instructions.** For still devices, inspect the viewer-facing surface separately from what the user can see. If the visible side is uncertain, cite the device and supported action only. In 157 the checked evidence is the woman holding a phone and the browsing and first-order wording. The same photo occurs in 37 and 242. In 326 the instruction covers the scheduled preview and both publishing statuses. Confirmation on both channels is the counting rule, separate from the words actually present in the ad.

**Zoom.** A text-only locator quotes the tentative label and its uncertainty and names a region with percentage bounds. The second inspection crops the same original pixels before Lanczos enlargement. It does not receive the candidate text. It counts against the two-call budget. The second slot can also be needed to check a different asset. For required text, the planner considers zoom before spending that slot. The trace binds the crop to the locator response, asset, frame times and read. Enlargement does not restore missing detail.

**Controlled comparison.** The planner reran on all five zoomed requests with zoom disabled. Only 456 changed clearance or funding. At 00:09.147–00:10.789 the central popup heading reads “Quick Share” at moderate confidence despite blur. The review cleared ad_194 for $160 in scope_1303. The other edit still failed. The 268 crop confirmed the “New automation” heading. The 402 and 404 crops did not resolve the partial can label. The 639 crop showed the address in two lines. See the ledger for verbatim reads. The no-zoom comparison, development retries and superseded runs are excluded from scored usage.

**Measured against fd3c3de.** The 500-row comparison found 456 byte-identical rows. Evidence and rationale changed on 44, creative recommendations on 39 and comparisons on 36. Only the allocation and balance of case 456 changed. All decision metrics and all 11 historical operational rows were identical. The CSV has 96 completed comparisons and 105 proposals. Case 242 now explains the absence of causal evidence without proposing an optional test.

The [usage report](../evaluation/usage_report.md) covers 2,918 Muse responses including 195 inspections, 14,897,389 tokens and $3.876535 at list rates. The scored export had two live calls and zero fallbacks. All 500 contract checks and deterministic evaluations passed. Model judging remains pending. No previous judge responses are included. CSV SHA-256 `86d6d769735d17e252dd8b38f1a2cf1a9ca342ec8dae613ae031fb7355fab93a`.

## Plain allocation rationales

### 13 December 2026 · offline export and deterministic review

[Writer logic](../rationale.py) uses the cutoff packet and validated decision after the original draft passes its checks. The model requests, solver and booking rules are unchanged. The writer records the extra sources in its trace. The evaluator independently derives contextual costs from the cited delivery spend and unique matching outcome report.

**Delivery breakdown.** For 44 requests the writer locates a pair of ads with opposite cost rankings by device, operating system or placement. It compares exact spend per qualifying outcome before rounding, keeps each ad in its market and identifies ineligible and zero-cap scopes separately. It makes no inference about the pooled winner. In 543 ad_85 leads on eligible Hyderabad iOS at $5.01 versus $8.65. On ineligible Android ad_86 leads at $4.14 versus $9.52. For 94 the two ads also differ in market. Net value and maximum-volume decisions retain their own primary results.

**Availability and reports.** In 34 local approval decisions the current signed ceilings explain both markets. A zero approval and an exhausted backup leave cash held. If the main placement uses the whole budget, approved backup capacity remains unused. For 38 named funnel-only references the qualifying count is unreported. In 582 and 274 the only observations are 1,004 and 1,180 outbound clicks respectively. A reported count of zero does not enter that path.

**Funnel.** Twelve answers identify earlier events and the qualifying definition. Checkout starts and cart counts remain unknown where only orders were reported. Six signed replacements cite both versions. In 604 the signed review cut ad_72 from 60 to 30, below ad_71 at 42. In 272 it cut ad_09 from 273 to 143, below ad_11 at 195.

**Sampled video.** Forty rows change wording or evidence. The inspection trace preserves the original response. The writer quotes excerpts and qualifies negative observations in the rationale, creative guidance and comparison text. Sampling cannot establish absence across a video. The starting CSV already described the closing box in 150 and the Buy and Payment Received text in 258. The latter row is identical. The language checks are heuristic and do not cover every possible paraphrase or verify unseen frames.

**Measured against 669ef93.** [Case lists and before/after examples](rationale-diff.md) cover 168 changed rows and 332 identical rows. All 500 allocations, balances and decision metric arrays match exactly. Evidence changed on 163 rows, rationales on 143, comparisons on 13 and creative recommendations on seven. All 80 tests passed. The deterministic sample baseline matched 37/37 plans and 270 metric pairs. Scored contract and deterministic review passed 500/500 with zero fallbacks. All 2,918 generation calls replayed from cache. The [usage report](../evaluation/usage_report.md) counts 14,897,389 tokens at $3.876535 list cost, with zero new provider calls. No judge rerun or carried verdicts. CSV SHA-256 `c3d3b6f0bf46c5d3e25241be20fb39fe88b2ffa8ee8fddf053a28911dfea1f57`.

## Model-written allocation rationales

### 13 December 2026 · writer and provenance checks

The previous export from fd8c7f7 replaced 128 accepted drafts in `explain()`. That function has been removed. [Required facts](../rationale.py) now enter the [writer](../writer.py) before generation. The model writes the rationale and required evidence notes. Code expands event and metric labels and removes duplicate parenthetical field names. It preserves the model's numeric formatting. Other solver citations remain available.

**Source roles.** The earlier creative versus operational classification did not distinguish approval from backup and was absent on many local decisions. The planner now classifies relevant active limit reasons and report measurement definitions, after economic planning. Every role needs an exact source ID and supporting quotation. There were 78 such calls, included in intent scope usage. They covered 34 pairs of approvals and backups, 38 missing-outcome references including 19 incomplete windows, and six signed replacements. Note substrings no longer select these branches. A source quotation establishes provenance but cannot guarantee semantic accuracy.

**Writing and repair.** The writer receives both sides of a reversal with their eligible status and caps, or the applicable limit IDs, observed and missing counts, reporting coverage and superseded records. Verification checks dimension and ad-specific prices within each side, mixed eligibility, dated approval IDs with their ceilings and markets, held balance, explicit “not reported” wording, funnel counts and signed changes as applicable. The model gets one repair if rejected. A template can be used on these rows only after two rejected drafts. It uses the same facts and validation. Missing model replies fail the run. Other requests retain their existing retry rules.

**Provenance.** The scored evaluator rechecks the recorded replies in order, rejects unnecessary repairs and premature templates, and compares the rendered text and source notes with the CSV. The [case diff](writer-diff.md) shows 44 delivery breakdowns, 34 approval decisions, 38 references and 12 funnel explanations. All 128 first drafts passed, supplying 669 required evidence notes. No repairs on these 128 and zero writer templates across all 500. Tests cover valid first drafts, successful repair, two invalid drafts, overwritten evidence and overwritten text.

**Measured against fd8c7f7.** Exactly 128 rows changed, each in rationale and evidence only. The other 372 rows are identical. The original planning fields and all 500 allocations, balances, decision metrics, creative recommendations and comparisons match exactly. Contract and deterministic checks passed 500/500. The sample baseline matched 37/37 and 270 metric pairs. No judge calls or verdict reuse.

The revised writer and classification requests were generated with Muse Ember 1.1 before the final cached export. The [usage report](../evaluation/usage_report.md) accounts for 2,996 cached generation responses including all accepted new requests, 14,893,005 tokens and $3.929039 at list rates. Development probes are excluded. CSV SHA-256 `e99cef8daf7e3686ee91bb86d9446241e6b6e0cfe24a592bcf85b0adb5ebe6f7`.

## Decision-first final writer

### 13 December 2026 · frozen export

The [final writer](../brief.py) gets a single case and can return only the rationale. Keeping the original validated draft makes the comparison findings, test terms and creative edits reproducible independently of this pass. For nine matching click pairs the prompt includes the peer and campaign counts and report IDs. The model writes the contrast. No code sentence precedes it.

[Required-fact checks](../rationale.py) consider the answer and relevant cited notes together. The original model notes remain, with supporting calculations and source links added where needed. Reversal answers still name the dimension, both sides and their observed leaders. Local decisions name the approval ID. A held balance must be explicit even when it equals a funded amount. Formatting removes redundant decimal zeros from dollars and rates. Literal inspection text is preserved.

[Distribution and examples](brief-diff.md) compare the export against bbef12f. The median moved from 554.5 to 225 characters. 490/500 fall within 150–300 and 395/500 contain three sentences. All 500 allocations, balances, metric arrays, comparisons, creative recommendations and ordered citation IDs match the baseline. The [evaluator](../evaluation/evaluate.py) checks the first accepted final response. 424 first replies passed and 76 cases needed repairs. No templates or generation fallbacks. Shortening can omit nuance and deterministic checks cannot guarantee the interpretation of every phrase.

Muse timeouts and provider quotas required staged generation with the configured fallbacks. Accepted final replies by model were gemini-3.1-flash-lite (174), gemini-3.5-flash-lite (188), muse-ember-1.1 (138). The [usage report](../evaluation/usage_report.md) covers 3,593 generation responses, 16,397,206 tokens and $4.463877 at list prices. The final export used the cached calls. No judge ran or supplied verdicts. Contract checks and deterministic review passed 500/500. The sample baseline matched 37/37 plans and 270 metric pairs. CSV SHA-256 `ca70ae56544dbdd0a07e0647ef87f979f78cd13340903e1546a0a89ab95788a0`.

## Cross-family review

### 13 December 2026 · Spark rewrite

The previous export used the Gemini fallback after Ember timeouts for 362 of 500 short rationales (188 Gemini 3.5 Flash-Lite and 174 Gemini 3.1 Flash-Lite). Initial reviews raised concerns about invented restrictions and missing-outcome claims. We stopped the Meta reviews, discarded those verdicts and kept only the 138 Gemini reviews of unchanged Ember answers and the separate Gemini calibration.

[Rewrite](../rewrite.py) replayed the original generation from cached responses. Eight workers sent the 362 selected short-answer requests to Muse Spark 1.3 Contributor. The prompt, verifier and three-repair limit stayed the same. Four rejections retain the earlier verified Ember draft. No Gemini writer is available in the replacement pass. [Contributor mode](https://dev.meta.ai/docs/pricing-rate-limits) permits training on submitted inputs and outputs.

Spark wrote all 362 replacements. 349 passed immediately, 12 after one repair and one after two. The 376 responses used 216,131 input and 1,418,525 output tokens, $0.305318 at list rates. The [full comparison](spark-diff.md) checks all columns against cb4cba9. Exactly 362 rationales changed and all 138 other rows stayed identical. Every evidence detail, source ID, booking, balance, metric, comparison and creative recommendation matched. The new median is 214 characters and 499 of 500 answers are within 150–300. The CSV SHA-256 is `39d2c9cbc9785bf7d0c1efe46cce25d86ae98f7da01005894abb09eaf8fe832c`.

In case 256 the new answer compares observed order costs without inventing an efficiency threshold. In 377 it refers to missing install evidence and no longer says first fulfilled orders are missing. In 441 it compares both download costs and says both deliveries meet the limit. These are model responses and can still contain errors.

Gemini 3.5 Flash-Lite with Gemini 3.1 Flash-Lite fallback was the first choice for all Ember and Spark answers. The [evaluator](../evaluation/evaluate.py) rechecks the accepted writer reply and verifies the full prompt and model request hashes before accepting a saved review. It asks for unsupported claims in the rationale and evidence details, including invented rules or thresholds. The [flag list](../evaluation/flags.md) preserves the judge's reasons for human review. The final review does not alter generation.

Historical sample traces used an older inspection protocol and failed current provenance checks. Calibration uses deterministic sample selections, cutoff records and indexed media with the published answers. The [evaluation](../evaluation/evaluation.md) separates Gemini's calibration flag on case 18 from deterministic findings on 13, 636 and 637. The [usage report](../evaluation/usage_report.md) excludes calibration and superseded development calls from scored totals.

**Quota checkpoint.** The deterministic review passed all 500 cases. Both Gemini models returned HTTP 429 daily quota errors after 302 new reviews. Combined with 138 verified original replies, the judge returned 375 PASS and 65 FLAG across 440 cases. Gemini 3.5 supplied 179 responses and Gemini 3.1 supplied 261. The other 60 had deterministic verdicts only at this checkpoint. The generation cost was $4.619632 and completed scored reviews added $0.592983 at list rates.

### Same-family completion

On December 13 the evaluator sent only the 60 unjudged Spark answers to Muse Ember 1.1. It verified the checkpoint and restricted this path to Spark writers. Two workers with exponential backoff completed the queue in 11 minutes 52 seconds, within the 30-minute limit. All 60 returned PASS. The run needed no Ember retries. These reviews are labeled **same-family (Meta)** because both models are from Meta. Their errors may be correlated. Cases without replies would be labeled **not judged** and excluded from model totals.

The 440 **cross-family (Gemini)** review records stayed byte-identical. Together the 500 model reviews produced 435 PASS and 65 FLAG, with no cases left unjudged. All 500 deterministic checks passed. The [flag list](../evaluation/flags.md) includes the rationale, booking and reasons for each flag. The 60 Ember calls added 473,038 tokens and $0.106436 at list prices. The scored generation and judge chains together used 19,909,771 tokens at $5.319051, excluding gold calibration and the earlier media index. No output field changed during review.

### Reconciliation of objections

[Reconciliation](../evaluation/evaluation.md#reconciliation-of-judge-flags) reports the original verdicts separately from the numeric review. The [report code](../evaluation/reconcile.py) binds the review annotations to this CSV and these judge reasons, after verifying the stored replies, recomputing the metrics and replaying the placements. It counts each case once. Of 65 flagged cases, 53 contain a budget or cap objection contradicted by the request-level figures and five contain a contradicted metric or ranking objection. The other seven include a supported evidence objection in case 89. Its pending rate is valid, but secondary-report_655 supplies a denominator of 522. An arithmetic match does not validate every statement. This review made no changes to generation, labels or judge text.
