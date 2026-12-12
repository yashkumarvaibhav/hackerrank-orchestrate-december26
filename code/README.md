# Campaign allocation agent

## Today

Extract the archive into an empty directory. Put the supplied `dataset/` beside `main.py` and run the commands from that directory. In the development checkout run them from `code/` with the original dataset at the repository root. The CSV goes beside the dataset.

Use Python 3.10+ with SQLite support. There are no third-party Python packages to install. Video inspection invokes the **FFmpeg executable** on PATH. The measured environment used Python 3.12.3 and FFmpeg 6.1.1 on Linux. Match that decoder for replay because encoded PNG bytes enter the request hash.

### Reproduce output.csv offline

```sh
python3 main.py --offline
```

This is the one-command scored run. It needs no keys or network. Expect 500 cases, zero fallbacks and SHA-256 `9ee768b4bbe0694b48b1089e387a13385715ec797cae468490715b8d4357d83b`. A fallback makes scored replay exit unsuccessfully. The runner rebuilds the evidence, model requests, decisions and CSV, writing fresh traces to `.planner/replayed/`.

The shipped response cache lives **inside** [the scored traces](replay/traces/). Planner and writer call records hold 2,165 distinct generation responses across 2,231 calls, indexed by the hash of the request and schema. Runner records capture elapsed time and fallback status. The [visual index](media/observations.json) stores earlier observations. Replay uses neither a previous CSV nor saved allocations as input.

Fresh intent calls return a required nullable `keep_cue` object with a verbatim question quote. The measured calls predate this field. To preserve their raw responses, replay uses the original wire schema and joins the recorded cue decision by the first intent request hash. The migration saved 54 quoted requests and 446 nulls as `recorded_keep_cue`. Both paths validate the quote against the request before creative review and writing.

### Run the evaluator after generation

```sh
python3 evaluation/main.py
python3 evaluation/evaluate.py scored --offline
```

The first command validates the CSV contract. The second reconstructs each plan from the new planner trace (or the packaged trace if no replay directory exists), rechecks source visibility, tool calls, citations, counts, limits, costs and allocations, and rebuilds the judge input. It verifies the input signature and deterministic checks against [the 500 evaluation records](replay/verdicts/), then parses the original judge replies again. A mismatch fails verification. A FLAG is a review finding. See [case reasons](evaluation/evaluation.md) and [usage and rates](evaluation/usage_report.md).

The independent judge reviews evidence, reasoning and decision with the request, brief, answer, linked records, assignments and media observations. It reads descriptions rather than raw pixels. Any failed deterministic check or flagged axis yields one FLAG. The judge cannot edit the plan.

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

The two-tool budget is shared across inspection and lookup. A runner exception holds the full balance for that case and records a diagnostic. Peer ads provide context only. Pending results stay distinct from confirmed zeros.

For completed comparisons the agent follows assignments to deliveries, pools counts and spend within each arm and checks both the primary result and secondary limit. It attributes a difference to an individual creative detail only when isolated. Otherwise the comparison covers the whole package. A proposed test specifies the change, controls and decision criteria. Priced tests check both arms and fees against the post-rollout balance, plus inventory, delivery time and reporting lag when specified. A proposal leaves today's balance untouched.

## Measured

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

These estimates spread recorded usage over 500 requests, including cache hits. Offline replay adds zero provider charges. The recorded Meta promotion makes muse-ember-1.1 free only until **December 15, 2026** (through December 14). The shipped cache makes reproduction independent of that offer. Google quotas and provider billing can change actual charges. Groq openai/gpt-oss-120b was available as a fallback and supplied no scored responses.

For a fresh generation run in a separate extraction, set `META_MODEL_API_KEY` in the environment and run `python3 main.py`. Optional fallback keys are `GEMINI_API_KEY` and `GROQ_API_KEY`. Live evaluation uses `python3 evaluation/evaluate.py scored` with the Google key. Live calls transmit case evidence to providers and may incur charges.

## Not built

There is no guarantee of identical live answers at temperature zero. Model versions, repairs, availability, the new intent schema and video decoding can change responses. The archive covers scored replay only. It excludes development snapshots and sample caches. There is no scored ground truth here, so judge agreement cannot establish accuracy or rule out missed errors.
