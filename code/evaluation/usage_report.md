# Model usage and cost

The final 500-request CSV has SHA-256 `861a26826dd967e1bbd197629c1e870ce7bdbda459c3710ee30081e264020c7a`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. Final evaluation verifies each frozen answer against an exact judge input signature. Cached judgments can predate the final export. It is shown separately and in the end-to-end total. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| intent | Meta | muse-ember-1.1 | 662 | 662 | 0 | 0 | 329,466 | 1,069,964 | 1,399,430 | 0.397550 |
| creative review | Meta | muse-ember-1.1 | 255 | 255 | 0 | 0 | 281,406 | 914,502 | 1,195,908 | 0.339774 |
| inspection | Meta | muse-ember-1.1 | 201 | 201 | 0 | 0 | 176,985 | 806,529 | 983,514 | 0.294674 |
| planner | Meta | muse-ember-1.1 | 510 | 510 | 0 | 0 | 1,880,106 | 2,203,095 | 4,083,201 | 0.902691 |
| writer | Meta | muse-ember-1.1 | 610 | 610 | 0 | 0 | 1,721,368 | 3,946,577 | 5,667,945 | 1.501798 |
| judge | Meta | muse-ember-1.1 | 500 | 470 | 30 | 0 | 1,652,416 | 1,648,851 | 3,301,267 | 0.692767 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 2238 | 0 | 4,389,331 | 8,940,667 | 13,329,998 | 26,660.00 | 3.436487 | 0.00687297 |
| Judge | 500 | 30 | 1,652,416 | 1,648,851 | 3,301,267 | 6,602.53 | 0.692767 | 0.00138553 |
| Generation and judge | 2738 | 30 | 6,041,747 | 10,589,518 | 16,631,265 | 33,262.53 | 4.129254 | 0.00825851 |
| Live generation only | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Live generation and judge | 30 | 30 | 133,445 | 109,812 | 243,257 | 486.51 | 0.047775 | 0.00009555 |
| Including one full media index | 2822 | 30 | 6,124,015 | 10,739,695 | 16,863,710 | 33,727.42 | 4.187574 | 0.00837515 |

## Indexing and sample calibration

The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. The final sample calibration calls below are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| generated calibration | Meta | muse-ember-1.1 | 37 | 0 | 37 | 0 | 203,631 | 125,421 | 329,052 | 0.058152 |
| worked calibration | Meta | muse-ember-1.1 | 37 | 0 | 37 | 0 | 193,215 | 137,327 | 330,542 | 0.061589 |

## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens. Provider probes and superseded runs are excluded.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
