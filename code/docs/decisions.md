# Decision log · 12 December 2026

The [writer update](#grounded-writer) supersedes the earlier stage notes below. Run the two-stage pipeline with `--samples` or `--pilot`. Use `--baseline` for deterministic decisions only.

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
