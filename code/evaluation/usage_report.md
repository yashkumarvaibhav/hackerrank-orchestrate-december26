# Model usage and cost

The final 500-request CSV has SHA-256 `80da1c6edcad6cf57f97c69d1e8aa8876b0783611f4a3d5f58e3a65d4a532fa5`. The generation total covers the planner and writer response chains that produced it, including repairs and locally reused responses. The judge ran after the CSV was frozen. It is shown separately and in the end-to-end total. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| planner | Google | gemini-3.1-flash-lite | 2 | 2 | 0 | 0 | 9,503 | 1,121 | 10,624 | 0.004057 |
| planner | Google | gemini-3.5-flash-lite | 2 | 2 | 0 | 0 | 9,482 | 1,094 | 10,576 | 0.005580 |
| planner | Meta | muse-ember-1.1 | 508 | 508 | 0 | 0 | 1,885,531 | 2,201,170 | 4,086,701 | 0.902397 |
| planner | Groq | openai/gpt-oss-120b | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0.000000 |
| writer | Meta | muse-ember-1.1 | 556 | 518 | 38 | 0 | 1,198,008 | 3,714,068 | 4,912,076 | 1.383784 |
| judge | Google | gemini-3.1-flash-lite | 177 | 0 | 178 | 1 | 628,821 | 32,524 | 661,345 | 0.205991 |
| judge | Google | gemini-3.5-flash-lite | 323 | 0 | 327 | 4 | 1,158,535 | 50,659 | 1,209,194 | 0.474208 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 1068 | 39 | 3,102,524 | 5,917,453 | 9,019,977 | 18,039.95 | 2.295818 | 0.00459164 |
| Judge | 500 | 505 | 1,787,356 | 83,183 | 1,870,539 | 3,741.08 | 0.680199 | 0.00136040 |
| Generation and judge | 1568 | 544 | 4,889,880 | 6,000,636 | 10,890,516 | 21,781.03 | 2.976017 | 0.00595203 |
| Live generation only | 38 | 39 | 72,825 | 223,328 | 296,153 | 592.31 | 0.083263 | 0.00016653 |
| Live generation and judge | 538 | 544 | 1,860,181 | 306,511 | 2,166,692 | 4,333.38 | 0.763462 | 0.00152692 |
| Including one full media index | 1652 | 544 | 4,972,148 | 6,150,813 | 11,122,961 | 22,245.92 | 3.034338 | 0.00606868 |

## Separate prior indexing and sample calibration

Local media observations were read without an API request during generation. The packaged index records one historical error and 84 responses. The final sample calibration calls below are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| generated calibration | Google | gemini-3.5-flash-lite | 37 | 0 | 37 | 0 | 250,329 | 5,092 | 255,421 | 0.087829 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |
| worked calibration | Google | gemini-3.5-flash-lite | 37 | 0 | 37 | 0 | 239,875 | 5,044 | 244,919 | 0.084572 |

## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. The rejected request returned no usage.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
