# Campaign allocation agent

## Today

Extract the archive into an empty directory. Put the supplied `dataset/` beside `main.py` and run the commands from that directory. In the development checkout run them from `code/` with the original dataset at the repository root. The CSV goes beside the dataset.

Use Python 3.10+ with SQLite support. There are no third-party Python packages to install. Video inspection invokes the **FFmpeg executable** on PATH. The measured environment used Python 3.12.3 and FFmpeg 6.1.1 on Linux. Match that decoder for replay because encoded PNG bytes enter the request hash.

### Reproduce output.csv offline

```sh
python3 main.py --offline
```

This is the one-command scored run. It needs no keys or network. Expect 500 cases, zero fallbacks and SHA-256 `861a26826dd967e1bbd197629c1e870ce7bdbda459c3710ee30081e264020c7a`. A fallback makes scored replay exit unsuccessfully. The runner rebuilds the evidence, model requests, decisions and CSV, writing fresh traces to `.planner/replayed/`.

The shipped response cache lives **inside** [the scored traces](replay/traces/). Planner and writer call records hold 2,171 distinct generation responses across 2,238 calls, indexed by the hash of the request and schema. Runner records capture elapsed time and fallback status. The [visual index](media/observations.json) stores earlier observations. Replay uses neither a previous CSV nor saved allocations as input.

Each scored intent response supplies a nullable `keep_cue` field. Positive classifications need a verbatim quotation from the question. Both live generation and replay validate the same schema.

### Tests and sample scoring

Run the regression suite and score the deterministic baseline against the supplied worked examples without keys.

```sh
python3 -m unittest discover -s . -v
python3 main.py --samples --baseline --output sample-run.csv
python3 evaluation/main.py --samples sample-run.csv
```

The scorer checks allocations, balances, primary and secondary metrics, and source-ID overlap. To score a fresh model run, omit `--baseline` with provider credentials available. Keep the separate sample output path so the scored CSV stays intact.

### Run the evaluator after generation

```sh
python3 evaluation/main.py
python3 evaluation/evaluate.py scored --offline
```

The first command validates the CSV contract. The second reconstructs each plan from the new planner trace (or the packaged trace if no replay directory exists), rechecks source visibility, tool calls, citations, counts, limits, costs and allocations, and rebuilds the judge input. It verifies the input signature and deterministic checks against [the 500 evaluation records](replay/verdicts/), then parses the original judge replies again. A mismatch fails verification. A FLAG is a review finding. See [case reasons](evaluation/evaluation.md) and [usage and rates](evaluation/usage_report.md).

The judge uses a separate Muse Ember 1.1 call to review evidence, reasoning and decision with the request, brief, answer, linked records, assignments and media observations. It reads descriptions rather than raw pixels. Any failed deterministic check or flagged axis yields one FLAG. The judge cannot edit the plan. Both Gemini judges reached their daily quotas and Groq returned HTTP 403. Using the same model as the writer can correlate errors.

### Per-case pipeline

```text
Request + brief + eligible scopes + records available by as_of
  |
  v
Intent ── mode, conditional test, placement rule, cue to preserve
  |
  v
Creative review when required ── copy, CTA, ordered assets, played windows
  |                              inspect_media → still or sampled video frames
  v
Planner ── cited reports, active terms, signed inventory, optional lookup
  |        validate quotes and types → repair / next provider → hold if exhausted
  v
Solver ── exact ratios, integer cents, caps, reservations, test feasibility
  |
  v
Writer ── frozen amounts + comparison facts → validate numbers and citations
  |       retry invalid drafts → grounded template if exhausted
  v
Serialize → output.csv → independent contract and decision checks
```

The two-tool budget is shared across inspection and lookup. If a tool slot remains after approval, the planner can check an exact served video segment for a possible edit. A clip recommendation requires a matching asset and interval. The evidence includes the inspection answer verbatim. Without that observation the writer can suggest a copy change instead. The writer sees the visible outcomes and secondary reports for referenced deliveries, including peer results and checks outside the main limit. Copy references are checked against the source text. A runner exception holds the full balance for that case and records a diagnostic. Peer ads provide context only. Pending results stay distinct from confirmed zeros.

For completed comparisons the agent follows assignments to deliveries, pools counts and spend within each arm and checks both the primary result and secondary limit. It attributes a difference to an individual creative detail only when isolated. Otherwise the comparison covers the whole package. A proposed test compares one unchanged funded ad in the test market with a single edit of that ad. A specific conditional zero-outcome request can instead target an unfunded ad. When the whole budget is held, the comparison is prospective only. The writer lists the fixed controls and decision criteria. All 105 proposals quote the current control copy in evidence. Ten respond to explicit settled-zero conditions. Priced tests check both arms and fees against the post-rollout balance, plus inventory, delivery time and reporting lag when specified. A proposal leaves today's balance untouched.

## Measured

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

These estimates spread recorded usage over 500 requests, including cache hits. Offline replay adds zero provider charges. The recorded Meta promotion makes muse-ember-1.1 free only until **December 15, 2026** (through December 14). The shipped cache makes reproduction independent of that offer. Google quotas and provider billing can change actual charges. Groq openai/gpt-oss-120b was available as a fallback and supplied no scored responses.

For a fresh generation run in a separate extraction, set `META_MODEL_API_KEY` in the environment and run `python3 main.py`. Optional fallback keys are `GEMINI_API_KEY` and `GROQ_API_KEY`. For a separate live review using the same provider, run `python3 evaluation/evaluate.py scored --muse`. The default live evaluator uses the Gemini chain. Live calls transmit case evidence to providers and may incur charges.

## Not built

There is no guarantee of identical live answers at temperature zero. Model versions, repairs, availability, the new intent schema and video decoding can change responses. See the [decision history](docs/decisions.md#grounded-recommendations), [case diff](docs/grounding-diff.md) and [exploration notes](docs/exploration.md). The archive covers scored model replay only. It excludes development snapshots and sample caches. There is no scored ground truth here, so judge agreement cannot establish accuracy or rule out missed errors.
