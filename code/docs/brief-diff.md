# Decision-first rationales

Compared with commit `bbef12f`, the exported strings for allocations, balances, metrics, creative recommendations and comparisons match byte for byte in all 500 rows. All source IDs are unchanged and in the same order. The rationale changed in 500 rows and evidence details in 342.

Character counts use decoded CSV fields. Quartiles and percentiles use linear interpolation across the sorted values. Sentence counts split at whitespace following a period, question mark or exclamation mark.

| Set | Min | P25 | Median | P75 | P90 | P95 | Max | Under 150 | 150–300 | Over 300 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Worked examples | 127 | 158 | 171 | 187 | 223.8 | 241.8 | 256 | 6 | 31 | 0 |
| Before | 199 | 425.25 | 554.5 | 670.25 | 806.1 | 951.6 | 1308 | 0 | 27 | 473 |
| After | 127 | 204 | 225 | 236 | 247 | 253.1 | 294 | 10 | 490 | 0 |

## 543 · Operating system

**Before · 528 characters**

We fund $120.00 for ad_85 in scope_1003, where its confirmed cost per outcome is $5.01 compared with $8.65 for ad_86 and its confirmed first-order delivery failure rate is 7.38% against a 10.00% limit. By operating system, the iOS side in Hyderabad under scope_1003 is eligible, with ad_85 $5.01 ranking ahead of ad_86 $8.65. By operating system, the Android side in Hyderabad under scope_1004 is ineligible and historical context only, with ad_86 $4.14 ranking ahead of ad_85 $9.52, so the ranking reverses by operating system.

**After · 214 characters**

Fund ad_85 $120 in scope_1003. The ranking reverses by operating system, with ad_85 leading on iOS at $5.01 per order while ad_86 leads on Android at $4.14. Only the iOS segment in scope_1003 qualifies for funding.


## 514 · Local approval

**Before · 561 characters**

We allocate $62.0 to ad_93. The confirmed cost per outcome for ad_93 is $6.15, compared with $4.1 for ad_92. For ad_93, the confirmed eligible air monarch iv return rate is 7.64%, which meets its 10.0% limit. ad-limit_401 covers ad_92 in California as approval with a $0.0 ceiling. ad-limit_403 covers ad_93 in New York as backup with a $62.0 ceiling. Local ceilings are the binding constraint, so the allocated $62.0 to ad_93 uses the available backup capacity. A balance of $63.0 remains held because no additional spend is available under the local ceilings.

**After · 209 characters**

Fund ad_93 $62 and Hold $63. Local ceilings are the binding constraint, so the allocated $62 uses the backup capacity under ad-limit_403 with a $62 ceiling, while ad-limit_401 restricts California spend to $0.


## 160 · Outbound clicks

**Before · 1048 characters**

Reported outbound clicks were 1539 for delivery_2050 (outcome-report_4307) and 900 for delivery_2047 (outcome-report_4306). The counts alone cannot establish a common target. delivery_2050 cannot set an engagement target for confirmed free-gift claims: it is a peer Lindt delivery in scope_1143 whose qualifying outcome is fulfilled_paid_chocolate_gift_order count 72, with no confirmed eligible gift claim outcome, unlike the Cadbury scope_1144 deliveries. Keep client spend on ad_21 in scope_1144, the funded allocation at 135 USD, with cost per outcome 8.11 USD, confirmed eligible gift claim count 140, and rejected eligible area claim rate 4 percent meeting the 8 percent limit. ad_23 in the same scope has cost per outcome 11.35 USD and count 100, with rejected eligible area claim rate 5.77 percent, and has no allocation today. Separate Lindt late_fulfillment_rate checks in other deliveries are not the secondary metric for this case. The peer-inspired delivery-to-door copy idea for ad_21 is suggested separately and does not prove sales.

**After · 233 characters**

Fund ad_21 $135. Peer delivery_2050 has 1539 outbound clicks vs client 900, but its 72 paid orders are not confirmed free-gift claims, so no target. ad_21 has 140 confirmed claims at $8.11; try delivery-to-door copy, though unproven.


## 604 · Signed review

**Before · 1186 characters**

Fund ad_71 with $150 for the next placement. On the primary measure, cost per outcome, ad_71 is $3.93 compared with $5.51 for ad_72, so ad_71 gives the lower cost per verified outcome. For the funded ad_71 placement, the secondary invalid campaign code rate is 6.67%, which meets the limit of 10% or less. The funnel starts with parlour directions tap, an early sign of interest, and ends with verified eligible in store purchase, the final outcome. A purchase counts only under the qualification rule of one eligible paid parlour purchase per campaign code, verified by the store receipt, excluding repeat campaign code use, a wrong parlour, or a missing eligible receipt. That is why taps and final results disagree: ad_71 has 225 parlour directions tap events and 42 verified eligible in store purchase events, while ad_72 has 200 parlour directions tap events and 30 verified eligible in store purchase events, and only the final verified purchases count toward cost per outcome. For ad_72, the signed review in outcome-report_2726 replaced the earlier count of 60 in outcome-report_2723 with 30, which changed the ranking so ad_72 no longer leads ad_71 on final verified purchases.

**After · 226 characters**

Fund ad_71 $150. Taps and final results differ because ad_71 has 225 parlour directions taps and 42 verified purchases, while ad_72 has 200 taps and 30 verified purchases. Only verified purchases count toward cost per outcome.


## 433 · Reporting deadline

**Before · 671 characters**

Keep the ad_24 rollout unchanged in scope_253: confirmed cost per outcome is 5.29 USD on 17 unique confirmed intended guide download outcomes, and failed guide delivery rate is 5.56 percent within the <= 8 percent limit. For the first-line test, Standard is 28 USD total, 24 required per arm, 30 available per arm, 12 capacity by deadline, result 2026-02-26, which misses the deadline; Accelerated is 22 USD total, 16 required per arm, 17 available per arm, 16 capacity by deadline, result 2026-02-25, and is the selected feasible slot. Propose the Accelerated first-line follow-up conditionally on that inventory remaining available; do not spend the held balance today.

**After · 127 characters**

Fund ad_24 $110. Hold $30. Accelerated gives result 2026-02-25, while Standard gives result 2026-02-26 and misses the deadline.
