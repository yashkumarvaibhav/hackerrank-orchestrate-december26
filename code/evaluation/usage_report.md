# Model usage and cost

The final 500-request CSV has SHA-256 `f7c16e5ee6fd0c9e19d94a2ecd78c2b1ea4128e72e6e25ee144fa8fe41bc94d2`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. Only deterministic checks ran. No judge calls are included. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| intent | Meta | muse-ember-1.1 | 662 | 662 | 0 | 0 | 329,466 | 1,069,964 | 1,399,430 | 0.397550 |
| intent scope | Meta | muse-ember-1.1 | 134 | 134 | 0 | 0 | 41,449 | 217,548 | 258,997 | 0.079043 |
| creative review | Meta | muse-ember-1.1 | 220 | 213 | 7 | 0 | 247,182 | 788,580 | 1,035,762 | 0.293306 |
| inspection | Meta | muse-ember-1.1 | 176 | 165 | 11 | 0 | 211,085 | 758,661 | 969,746 | 0.280307 |
| planner | Meta | muse-ember-1.1 | 510 | 510 | 0 | 0 | 1,880,106 | 2,203,095 | 4,083,201 | 0.902691 |
| writer | Meta | muse-ember-1.1 | 608 | 601 | 7 | 0 | 1,713,877 | 3,975,195 | 5,689,072 | 1.511290 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 2310 | 25 | 4,423,165 | 9,013,043 | 13,436,208 | 26,872.42 | 3.464187 | 0.00692837 |
| Judge | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Generation and judge | 2310 | 25 | 4,423,165 | 9,013,043 | 13,436,208 | 26,872.42 | 3.464187 | 0.00692837 |
| Live generation only | 25 | 25 | 64,438 | 133,776 | 198,214 | 396.43 | 0.051332 | 0.00010266 |
| Live generation and judge | 25 | 25 | 64,438 | 133,776 | 198,214 | 396.43 | 0.051332 | 0.00010266 |
| Including one full media index | 2394 | 25 | 4,505,433 | 9,163,220 | 13,668,653 | 27,337.31 | 3.522507 | 0.00704501 |

## Indexing and sample calibration

The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. Sample calibration calls are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.


## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens. Provider probes and superseded runs are excluded.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
