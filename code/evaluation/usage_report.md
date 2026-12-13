# Model usage and cost

The final 500-request CSV has SHA-256 `ca70ae56544dbdd0a07e0647ef87f979f78cd13340903e1546a0a89ab95788a0`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. Only deterministic checks ran. No judge calls are included. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| intent | Meta | muse-ember-1.1 | 1176 | 1176 | 0 | 0 | 586,651 | 2,072,550 | 2,659,201 | 0.766458 |
| intent scope | Meta | muse-ember-1.1 | 212 | 212 | 0 | 0 | 58,967 | 276,485 | 335,452 | 0.100897 |
| creative review | Meta | muse-ember-1.1 | 290 | 290 | 0 | 0 | 277,856 | 912,115 | 1,189,971 | 0.338690 |
| inspection | Meta | muse-ember-1.1 | 195 | 195 | 0 | 0 | 255,927 | 817,976 | 1,073,903 | 0.304206 |
| planner | Meta | muse-ember-1.1 | 510 | 510 | 0 | 0 | 1,880,106 | 2,203,095 | 4,083,201 | 0.902691 |
| writer | Google | gemini-3.1-flash-lite | 224 | 224 | 0 | 0 | 151,565 | 16,922 | 168,487 | 0.063274 |
| writer | Google | gemini-3.5-flash-lite | 232 | 232 | 0 | 0 | 154,379 | 15,990 | 170,369 | 0.086289 |
| writer | Meta | muse-ember-1.1 | 754 | 754 | 0 | 0 | 1,605,166 | 5,111,456 | 6,716,622 | 1.901371 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 3593 | 0 | 4,970,617 | 11,426,589 | 16,397,206 | 32,794.41 | 4.463877 | 0.00892775 |
| Judge | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Generation and judge | 3593 | 0 | 4,970,617 | 11,426,589 | 16,397,206 | 32,794.41 | 4.463877 | 0.00892775 |
| Live generation only | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Live generation and judge | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.000000 | 0.00000000 |
| Including one full media index | 3677 | 0 | 5,052,885 | 11,576,766 | 16,629,651 | 33,259.30 | 4.522198 | 0.00904440 |

## Indexing and sample calibration

The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. Sample calibration calls are excluded from the 500-request totals, as are earlier development pilots, superseded drafts, sample generation and offline verification.


## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens. Provider probes and superseded runs are excluded.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
