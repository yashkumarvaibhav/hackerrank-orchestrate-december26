# Campaign allocation agent

## Today

Extract the archive into an empty directory. Put the supplied `dataset/` beside `main.py` and run the commands from that directory. In the development checkout run them from `code/` with the original dataset at the repository root. The CSV goes beside the dataset.

Use Python 3.10+ with SQLite support. There are no third-party Python packages to install. Video inspection invokes the **FFmpeg executable** on PATH. The measured environment used Python 3.12.3 and FFmpeg 6.1.1 on Linux. Match that decoder for replay because encoded PNG bytes enter the request hash.

### Reproduce output.csv offline

```sh
python3 main.py --offline
```

This is the one-command scored run. It needs no keys or network. Expect 500 cases, zero fallbacks and SHA-256 `ca70ae56544dbdd0a07e0647ef87f979f78cd13340903e1546a0a89ab95788a0`. A fallback makes scored replay exit unsuccessfully. The runner rebuilds the evidence, model requests, decisions and CSV, writing fresh traces to `.planner/replayed/`.

The shipped response cache lives **inside** [the scored traces](replay/traces/). Planner and writer call records hold 3,492 distinct generation responses across 3,593 calls, indexed by the hash of the request and schema. Runner records capture elapsed time and fallback status. The [visual index](media/observations.json) stores earlier observations. Replay uses neither a previous CSV nor saved allocations as input.

Each scored intent response supplies a nullable `keep_cue` field. Positive classifications need a verbatim quotation from the question. A separate typed intent call classifies each extracted requirement as creative or operational and repeats its source ID and exact text. The complete limit notice supplies context when an extracted heading is incomplete. A second intent pass quotes the peer target, on-screen text requirement, requested video edit, ordinal variant and instruction when applicable. Both live generation and replay validate the same schema.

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
python3 evaluation/evaluate.py scored --offline --dry
python3 evaluation/reports.py --deterministic
```

The first command validates the CSV contract. The second checks the scored decisions against cutoff evidence, tool calls, metrics, eligibility, test terms and budget replay. The third rebuilds the [deterministic verdicts](evaluation/evaluation.md) and [usage report](evaluation/usage_report.md) from the bundled traces and generated CSV.

**Model judge pending.** This generation archive omits the previous run’s judge replies. The independent judge can review the request, brief, recommendation, linked records and media descriptions in a subsequent live run. It cannot edit the allocations.

### Per-case pipeline

```text
Request + brief + eligible scopes + records available by as_of
  |
  v
Intent ── mode, placement, target variant, visual edit, instructions and peer goal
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
Final writer → short decision with supporting facts in cited notes
  |
  v
Serialize → output.csv → independent contract and decision checks
```

The two-tool budget is shared across inspection and lookup. If a tool slot remains after approval, the planner can check an exact served video segment for a possible edit. A clip recommendation requires a matching asset and interval. The trace retains the full inspection. Video citations use verbatim excerpts with […] between separated passages. Without that observation the writer can suggest a copy change instead. The writer sees the visible outcomes and secondary reports for referenced deliveries, including peer results and checks outside the main limit. Copy references are checked against the source text. A runner exception holds the full balance for that case and records a diagnostic. Peer ads provide context only. Pending results stay distinct from confirmed zeros.

For completed comparisons the agent follows assignments to deliveries, pools counts and spend within each arm and checks both the primary result and secondary limit. It attributes a difference to an individual creative detail only when isolated. Otherwise the comparison covers the whole package. A proposed test compares one unchanged funded ad in the test market with a single edit of that ad. A specific conditional zero-outcome request can instead target an unfunded ad. When the whole budget is held, the comparison is prospective only. The writer lists the fixed controls and decision criteria. All 105 proposals quote the current control copy in evidence. Ten respond to explicit settled-zero conditions. Priced tests check both arms and fees against the post-rollout balance, plus inventory, delivery time and reporting lag when specified. A proposal leaves today's balance untouched.

For video intervals of at least ten seconds the inspector samples eleven frames including the closing shot. Observations describe sampled frames only. The writer checks indexed openings before suggesting a visual contrast and cites matched client and peer outbound clicks when assessing engagement targets.

### Who writes the rationale and when a template is used

For 128 allocation requests the writer receives structured facts about delivery reversals, current limits, missing reports or funnel stages. It writes the rationale and the required source notes. Existing solver citations outside that set may retain their original descriptions. Code displays metric and event labels in plain English. The evaluator reproduces the validation from raw writer replies and compares the accepted rationale and evidence with the CSV.

**A template is used only if the original draft and one repair both fail validation on these requests.** The repair receives the errors and must return all five JSON fields. A missing provider response is a run failure. A successful draft ends the process. The template uses the same evidence and must pass the same checks. Writer traces record `rationale_origin` as `draft`, `repair` or `template`. The other scored requests keep their existing writer path with up to five attempts and a conservative template on exhaustion. Any writer fallback is reported and causes the offline scored command to exit unsuccessfully.

**This export used zero templates across 500 rows.** All 128 required-facts drafts passed on their first attempt. The limit roles and reporting coverage come from a separate typed planner classification with source IDs and verbatim quotes. The report input is the measurement definition. These classifications do not affect ranking or spending.

### Decision-first final writer

[The last writer pass](brief.py) receives the question, allocations, remaining budget, validated draft and any required facts. Matched outbound clicks include both delivery IDs, source reports, roles and counts. It returns only a rationale. The first sentence must give the bookings or a full hold. The target is about three sentences and 150–300 characters, with a hard upper bound of 300. Supporting calculations remain in evidence details. The formatter normalizes dollar and percentage notation and preserves inspection quotations.

The short answer must still identify the reversal dimension and the approval ID when applicable. The verifier checks prices, eligibility, rates, counts and ceilings against the answer and cited details together. The final pass gets up to three repairs. Missing or exhausted replies fail the case without substituting a short template. The evaluator rechecks the recorded replies from `brief_start` and compares the first accepted text to the CSV. The earlier draft and template rules above apply before this pass.

### Video tests and small labels

When a requested visual experiment has no delivery segment report, the planner checks the indexed source window with `inspect_media`. The reference is the ad ID and exact source interval. It makes no claim about playback. Reframing and prompt edits use the opening. Reordering an existing demonstration requires inspecting that later shot. The writer checks the creative and challenger against the inspected control. The second named variant follows mention order in the request.

For uncertain small text, a text-only model proposes a named region and quotes both the tentative reading and its uncertainty. FFmpeg crops the same native frames and enlarges the pixels with Lanczos interpolation. The second inspection sees the enlarged images without the expected reading. It consumes the second tool slot. There is no third inspection. The supplied [comparison](docs/visual-test-diff.md) reports all zoom results and changes against a separate run with zoom disabled for those requests.

## Measured

The full run passed 500 contract checks with no generation fallbacks. See the [rationale diff](docs/brief-diff.md) for the exact columns that changed and [usage report](evaluation/usage_report.md) for model calls, token totals and cost per request. Cached responses count at list rates. Offline replay incurs no provider charges.

For a fresh generation run in a separate extraction, set `META_MODEL_API_KEY` in the environment and run `python3 main.py`. Optional fallback keys are `GEMINI_API_KEY` and `GROQ_API_KEY`. For a separate live review using the same provider, run `python3 evaluation/evaluate.py scored --muse`. The default live evaluator uses the Gemini chain. Live calls transmit case evidence to providers and may incur charges.

## Not built

There is no guarantee of identical live answers at temperature zero. Model versions, repairs, availability, the new intent schema and video decoding can change responses. See the [decision history](docs/decisions.md#decision-first-final-writer), [case diff](docs/brief-diff.md) and [exploration notes](docs/exploration.md). The archive covers scored model replay only. It excludes development snapshots and sample caches. There is no scored ground truth here, so judge agreement cannot establish accuracy or rule out missed errors.
