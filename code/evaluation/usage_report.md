# Model usage and cost

The final 500-request CSV has SHA-256 `1642ef56aa9be49c163ac955dcc464b8ee4997dac095477bbcf0e8fb36b9b779`. The generation total covers the planner and writer response chains that produced it, including repairs and locally reused responses. The judge ran after the CSV was frozen. It is shown separately and in the end-to-end total. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| planner | Google | gemini-3.1-flash-lite | 2 | 2 | 0 | 0 | 9,503 | 1,121 | 10,624 | 0.004057 |
| planner | Google | gemini-3.5-flash-lite | 2 | 2 | 0 | 0 | 9,482 | 1,094 | 10,576 | 0.005580 |
| planner | Meta | muse-ember-1.1 | 1299 | 1299 | 0 | 0 | 2,296,013 | 3,844,516 | 6,140,529 | 1.506302 |
| planner | Groq | openai/gpt-oss-120b | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0.000000 |
| writer | Meta | muse-ember-1.1 | 585 | 585 | 0 | 0 | 1,271,396 | 3,877,357 | 5,148,753 | 1.446073 |
| judge | Google | gemini-3.1-flash-lite | 216 | 215 | 1 | 0 | 785,789 | 40,116 | 825,905 | 0.256621 |
| judge | Google | gemini-3.5-flash-lite | 284 | 284 | 0 | 0 | 1,002,771 | 44,693 | 1,047,464 | 0.412564 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 1888 | 0 | 3,586,394 | 7,724,088 | 11,310,482 | 22,620.96 | 2.962011 | 0.00592402 |
| Judge | 500 | 1 | 1,788,560 | 84,809 | 1,873,369 | 3,746.74 | 0.669185 | 0.00133837 |
| Generation and judge | 2388 | 1 | 5,374,954 | 7,808,897 | 13,183,851 | 26,367.70 | 3.631196 | 0.00726239 |
| Live generation only | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Live generation and judge | 1 | 1 | 4,999 | 229 | 5,228 | 10.46 | 0.001593 | 0.00000319 |
| Including one full media index | 2472 | 1 | 5,457,222 | 7,959,074 | 13,416,296 | 26,832.59 | 3.689517 | 0.00737903 |

## Separate prior indexing and sample calibration

Local media observations were read without an API request during generation. The packaged index records one historical error and 84 responses. The final sample calibration calls below are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| generated calibration | Google | gemini-3.1-flash-lite | 1 | 0 | 1 | 0 | 10,188 | 199 | 10,387 | 0.002845 |
| generated calibration | Google | gemini-3.5-flash-lite | 36 | 36 | 0 | 0 | 240,103 | 4,926 | 245,029 | 0.084346 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |
| worked calibration | Google | gemini-3.5-flash-lite | 37 | 37 | 0 | 0 | 239,875 | 5,044 | 244,919 | 0.084572 |

## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
