# Model usage and cost

The final 500-request CSV has SHA-256 `39d2c9cbc9785bf7d0c1efe46cce25d86ae98f7da01005894abb09eaf8fe832c`. The generation total covers the intent (including proposal routing), creative review (including question selection), inspection, planner and writer response chains that produced it, including repairs and locally reused responses. Judge usage is separate and included in the combined total. All per-request averages use 500 requests.

## Scored workload

Responses include successful provider returns with usage even when output validation failed. Live attempts include unsuccessful transports in the recorded response chains. The judge totals count each of the 440 cross-family Gemini reviews once. Muse Ember 1.1 judge calls cover only Spark answers and are same-family (Meta). Spark responses include rejected attempts and repairs. Cache hits carry the original reported usage and incur no new network call. Errors include offline cache misses. Failed attempts have no reported tokens, so estimates omit unknown usage. Costs are USD at standard text list rates with no discounts, taxes or provider-side cache assumptions.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| intent | Meta | muse-ember-1.1 | 1176 | 1176 | 0 | 0 | 586,651 | 2,072,550 | 2,659,201 | 0.766458 |
| intent scope | Meta | muse-ember-1.1 | 212 | 212 | 0 | 0 | 58,967 | 276,485 | 335,452 | 0.100897 |
| creative review | Meta | muse-ember-1.1 | 290 | 290 | 0 | 0 | 277,856 | 912,115 | 1,189,971 | 0.338690 |
| inspection | Meta | muse-ember-1.1 | 195 | 195 | 0 | 0 | 255,927 | 817,976 | 1,073,903 | 0.304206 |
| planner | Meta | muse-ember-1.1 | 510 | 510 | 0 | 0 | 1,880,106 | 2,203,095 | 4,083,201 | 0.902691 |
| writer | Meta | muse-ember-1.1 | 754 | 754 | 0 | 0 | 1,605,166 | 5,111,456 | 6,716,622 | 1.901371 |
| writer | Meta | muse-spark-1.3-contributor | 376 | 0 | 376 | 0 | 216,131 | 1,418,525 | 1,634,656 | 0.305318 |
| judge | Google | gemini-3.1-flash-lite | 261 | 0 | 263 | 2 | 978,574 | 47,810 | 1,026,384 | 0.316358 |
| judge | Google | gemini-3.5-flash-lite | 179 | 0 | 221 | 42 | 689,424 | 27,919 | 717,343 | 0.276625 |
| judge | Meta | muse-ember-1.1 | 60 | 0 | 60 | 0 | 211,169 | 261,869 | 473,038 | 0.106436 |
| media | Meta | muse-ember-1.1 | 84 | 0 | 0 | 1 | 82,268 | 150,177 | 232,445 | 0.058321 |

| Scope | Responses | Live attempts | Input | Output | Total | Tokens/request | List USD | USD/request |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation | 3513 | 376 | 4,880,804 | 12,812,202 | 17,693,006 | 35,386.01 | 4.619632 | 0.00923926 |
| Judge | 500 | 544 | 1,879,167 | 337,598 | 2,216,765 | 4,433.53 | 0.699419 | 0.00139884 |
| Generation and judge | 4013 | 920 | 6,759,971 | 13,149,800 | 19,909,771 | 39,819.54 | 5.319051 | 0.01063810 |
| Live generation only | 376 | 376 | 216,131 | 1,418,525 | 1,634,656 | 3,269.31 | 0.305318 | 0.00061064 |
| Live generation and judge | 876 | 920 | 2,095,298 | 1,756,123 | 3,851,421 | 7,702.84 | 1.004737 | 0.00200947 |
| Including one full media index | 4097 | 920 | 6,842,239 | 13,299,977 | 20,142,216 | 40,284.43 | 5.377372 | 0.01075474 |

## Indexing and sample calibration

The media row above accounts for prior indexing once, separately from on-demand inspection. The generation total excludes prior indexing. The packaged index records one historical error and 84 responses. Sample calibration calls are excluded from the 500-request totals, as are earlier development pilots, superseded Gemini short drafts and their abandoned Meta reviews, sample generation and offline verification.

| Stage | Provider | Model | Responses | Cache hits | Live attempts | Errors | Input | Output | Total | List USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| worked calibration | Google | gemini-3.5-flash-lite | 37 | 0 | 41 | 4 | 227,563 | 5,075 | 232,638 | 0.080956 |

## Price basis

- [Meta Model API](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) lists Muse Ember 1.1 at $0.07 input and $0.35 output per million tokens. The introductory offer from December 8 through 14, 2026 makes eligible Meta API usage free during this run.
- [Meta Contributor pricing](https://dev.meta.ai/docs/pricing-rate-limits) lists Muse Spark 1.3 Contributor at $0.10 input and $0.20 output per million tokens. The estimate treats input as uncached.
- [Google Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) lists Gemini 3.5 Flash-Lite at $0.30 input and $2.50 output per million, and Gemini 3.1 Flash-Lite at $0.25 text input and $1.50 output per million. Both offer free tiers subject to quotas.
- [Groq GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) lists $0.15 input and $0.60 output per million. No Groq response contributed tokens. Provider probes and superseded runs are excluded.

Provider invoices and the billing tier of each API key were unavailable. List-price estimates are reproducible comparison costs. Actual charges depend on quotas and promotions.
