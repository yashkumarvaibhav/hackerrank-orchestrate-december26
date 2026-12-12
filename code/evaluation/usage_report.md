# Model usage and cost

The final 500-request CSV has SHA-256 `5b35c221bb80446b41388448a2a310934b7ace6bf4608d53d6d6078303c57e04`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. Final evaluation verifies each frozen answer against an exact judge input signature. Cached judgments can predate the final export. It is shown separately and in the end-to-end total. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| intent | Meta | muse-ember-1.1 | 662 | 662 | 0 | 0 | 291,269 | 1,094,843 | 1,386,112 | 0.403584 |
| creative review | Meta | muse-ember-1.1 | 267 | 267 | 0 | 0 | 284,187 | 1,042,217 | 1,326,404 | 0.384669 |
| inspection | Meta | muse-ember-1.1 | 193 | 193 | 0 | 0 | 162,241 | 759,643 | 921,884 | 0.277232 |
| planner | Meta | muse-ember-1.1 | 506 | 506 | 0 | 0 | 1,877,388 | 2,195,690 | 4,073,078 | 0.899909 |
| writer | Meta | muse-ember-1.1 | 591 | 591 | 0 | 0 | 1,318,566 | 3,778,275 | 5,096,841 | 1.414696 |
| judge | Google | gemini-3.1-flash-lite | 252 | 242 | 10 | 0 | 981,373 | 46,582 | 1,027,955 | 0.315216 |
| judge | Google | gemini-3.5-flash-lite | 248 | 248 | 0 | 0 | 852,174 | 39,300 | 891,474 | 0.353902 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 2219 | 0 | 3,933,651 | 8,870,668 | 12,804,319 | 25,608.64 | 3.380089 | 0.00676018 |
| Judge | 500 | 10 | 1,833,547 | 85,882 | 1,919,429 | 3,838.86 | 0.669118 | 0.00133824 |
| Generation and judge | 2719 | 10 | 5,767,198 | 8,956,550 | 14,723,748 | 29,447.50 | 4.049208 | 0.00809842 |
| Live generation only | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Live generation and judge | 10 | 10 | 45,383 | 1,798 | 47,181 | 94.36 | 0.014043 | 0.00002809 |
| Including one full media index | 2803 | 10 | 5,849,466 | 9,106,727 | 14,956,193 | 29,912.39 | 4.107529 | 0.00821506 |

## Indexing and sample calibration

The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. The final sample calibration calls below are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| generated calibration | Google | gemini-3.1-flash-lite | 5 | 5 | 0 | 0 | 36,670 | 857 | 37,527 | 0.010453 |
| generated calibration | Google | gemini-3.5-flash-lite | 32 | 32 | 0 | 0 | 216,554 | 4,390 | 220,944 | 0.075941 |
| worked calibration | Google | gemini-3.1-flash-lite | 4 | 0 | 4 | 0 | 24,016 | 783 | 24,799 | 0.007178 |
| worked calibration | Google | gemini-3.5-flash-lite | 33 | 33 | 1 | 1 | 217,220 | 4,494 | 221,714 | 0.076401 |

## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
