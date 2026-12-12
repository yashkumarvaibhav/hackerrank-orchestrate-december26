# Model usage and cost

The final 500-request CSV has SHA-256 `9ee768b4bbe0694b48b1089e387a13385715ec797cae468490715b8d4357d83b`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. Final evaluation verifies each frozen answer against an exact judge input signature. Cached judgments can predate the final export. It is shown separately and in the end-to-end total. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| intent | Meta | muse-ember-1.1 | 662 | 662 | 0 | 0 | 291,269 | 1,094,843 | 1,386,112 | 0.403584 |
| creative review | Meta | muse-ember-1.1 | 266 | 266 | 0 | 0 | 290,286 | 1,016,401 | 1,306,687 | 0.376060 |
| inspection | Meta | muse-ember-1.1 | 193 | 193 | 0 | 0 | 166,688 | 785,902 | 952,590 | 0.286734 |
| planner | Meta | muse-ember-1.1 | 510 | 510 | 0 | 0 | 1,880,106 | 2,203,095 | 4,083,201 | 0.902691 |
| writer | Meta | muse-ember-1.1 | 600 | 600 | 0 | 0 | 1,339,178 | 3,818,492 | 5,157,670 | 1.430215 |
| judge | Google | gemini-3.1-flash-lite | 253 | 241 | 12 | 0 | 986,229 | 46,598 | 1,032,827 | 0.316454 |
| judge | Google | gemini-3.5-flash-lite | 247 | 247 | 0 | 0 | 848,894 | 39,163 | 888,057 | 0.352576 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 2231 | 0 | 3,967,527 | 8,918,733 | 12,886,260 | 25,772.52 | 3.399283 | 0.00679857 |
| Judge | 500 | 12 | 1,835,123 | 85,761 | 1,920,884 | 3,841.77 | 0.669030 | 0.00133806 |
| Generation and judge | 2731 | 12 | 5,802,650 | 9,004,494 | 14,807,144 | 29,614.29 | 4.068313 | 0.00813663 |
| Live generation only | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Live generation and judge | 12 | 12 | 41,849 | 2,156 | 44,005 | 88.01 | 0.013696 | 0.00002739 |
| Including one full media index | 2815 | 12 | 5,884,918 | 9,154,671 | 15,039,589 | 30,079.18 | 4.126634 | 0.00825327 |

## Indexing and sample calibration

The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. The final sample calibration calls below are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| generated calibration | Google | gemini-3.1-flash-lite | 5 | 2 | 3 | 0 | 36,285 | 890 | 37,175 | 0.010406 |
| generated calibration | Google | gemini-3.5-flash-lite | 32 | 32 | 0 | 0 | 216,554 | 4,390 | 220,944 | 0.075941 |
| worked calibration | Google | gemini-3.1-flash-lite | 4 | 1 | 3 | 0 | 24,086 | 760 | 24,846 | 0.007162 |
| worked calibration | Google | gemini-3.5-flash-lite | 33 | 33 | 0 | 0 | 217,220 | 4,494 | 221,714 | 0.076401 |

## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
