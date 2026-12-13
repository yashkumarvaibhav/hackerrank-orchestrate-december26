# Writer provenance and output diff

Compared with fd8c7f7, all 500 allocations, balances, decision metrics, creative recommendations and comparisons are identical. All original planner choices match after excluding the new evidence classifications. Only rationale and evidence changed, together on 128 rows. The other 372 rows are identical.

All 128 first drafts passed, with zero repairs and zero templates. The writer supplied 669 required source notes. The evaluator rerenders the recorded responses, checks their provenance and compares both exported fields. Display formatting expands metric and event labels and removes redundant parenthetical field names. Other existing evidence entries can retain their original solver descriptions.

## Changed cases

### Delivery breakdowns (44)

49, 90, 94, 117, 169, 173, 175, 178, 183, 208, 211, 213, 214, 215, 234, 255, 270, 289, 295, 297, 316, 340, 342, 351, 362, 372, 387, 434, 447, 450, 460, 464, 484, 491, 519, 538, 543, 547, 593, 602, 603, 608, 611, 624

### Local approvals (34)

62, 115, 148, 191, 290, 312, 335, 365, 367, 370, 385, 398, 400, 423, 436, 443, 462, 467, 468, 473, 480, 488, 492, 499, 514, 544, 557, 567, 574, 576, 589, 617, 622, 629

### Unreported qualifying counts (38)

46, 57, 73, 99, 133, 140, 142, 152, 198, 217, 240, 273, 274, 277, 285, 287, 288, 306, 314, 325, 336, 350, 354, 364, 413, 425, 448, 469, 483, 485, 502, 517, 534, 573, 582, 587, 606, 607

### Funnel discrepancies (12)

65, 67, 135, 155, 199, 202, 272, 329, 339, 548, 554, 604

## Before and after

Previous rationale first, then the new writer rationale.

### Case 543

> Fund ad_85 in Hyderabad (scope_1003) with $120. Minimize cost per qualifying outcome using the first paid delivered eligible app order definition. The ranking reverses by operating system on cost per qualifying outcome. On Hyderabad iOS (eligible), ad_85 at $5.01 beats ad_86 at $8.65. On Hyderabad Android (ineligible), ad_86 at $4.14 beats ad_85 at $9.52. Both pass the 10% first order delivery failure rate limit (ad_85 7.38%, ad_86 7.32%).

> We fund $120.00 for ad_85 in scope_1003, where its confirmed cost per outcome is $5.01 compared with $8.65 for ad_86 and its confirmed first-order delivery failure rate is 7.38% against a 10.00% limit. By operating system, the iOS side in Hyderabad under scope_1003 is eligible, with ad_85 $5.01 ranking ahead of ad_86 $8.65. By operating system, the Android side in Hyderabad under scope_1004 is ineligible and historical context only, with ad_86 $4.14 ranking ahead of ad_85 $9.52, so the ranking reverses by operating system.

### Case 289

> Fund ad_136 in Northeast (scope_822) with $125. Minimize cost per qualifying outcome using the first submitted review of passing agent change definition. The ranking reverses by device on cost per qualifying outcome. On Northeast desktop (web) (eligible), ad_136 at $3.11 beats ad_135 at $6.78. On Northeast mobile (iOS) (eligible with a $0 cap), ad_135 at $3.73 beats ad_136 at $6.22. Both pass the 12% first exercise test failure rate limit (ad_135 9.84%, ad_136 9.41%).

> Fund ad_136 with $125.00 in scope_822. The device ranking reverses between the two sides. On device value desktop in scope_822, ad_136 $3.11 ranks ahead of ad_135 $6.78 on cost per outcome, and both ads are eligible with a $125.00 cap. On device value mobile in scope_821, ad_135 $3.73 ranks ahead of ad_136 $6.22 on cost per outcome, and both ads are eligible with a $0.00 cap, which is historical context only. For the funded placement, ad_136 in scope_822 has a first exercise test failure rate of 9.41% against a limit of 12.00%.

### Case 582

> Fund ad_72 in Parbhani (scope_1347) with $150. Minimize cost per qualifying outcome using the verified eligible in store purchase definition. delivery_2331 is ineligible and reports only 1004 outbound clicks. The qualifying count is not reported, so this delivery cannot benchmark the goal. Cost per outcome was $5.63 for ad_72 versus $7.68 for ad_71. Both pass the 10% invalid campaign code rate limit (ad_72 7.5%, ad_71 7.69%).

> We are funding ad_72 with $150.0. Its confirmed cost per outcome is $5.63, compared with $7.68 for ad_71, making ad_72 the lower-cost choice on the primary metric. For this funded placement, the confirmed invalid campaign code rate is 7.5%, within the limit of 10%. The reference delivery_2331 is a reference extract and is ineligible as a benchmark because it reports the funnel event outbound click with a count of 1004, rather than receipt-verified eligible in-store purchases, and its qualifying count is not reported.

### Case 514

> Fund ad_93 in New York (scope_983) with $62. Minimize cost per qualifying outcome using the retained eligible air monarch iv order definition. The current approval for ad_92 in California is $0 (ad-limit_401). The local backup ceiling for ad_93 in New York is $62 (ad-limit_403). Cost per outcome was $4.10 for ad_92 versus $6.15 for ad_93. Both pass the 10% eligible air monarch iv return rate limit (ad_92 7.41%, ad_93 7.64%). Hold $63 because both local ceilings are exhausted.

> We allocate $62.0 to ad_93. The confirmed cost per outcome for ad_93 is $6.15, compared with $4.1 for ad_92. For ad_93, the confirmed eligible air monarch iv return rate is 7.64%, which meets its 10.0% limit. ad-limit_401 covers ad_92 in California as approval with a $0.0 ceiling. ad-limit_403 covers ad_93 in New York as backup with a $62.0 ceiling. Local ceilings are the binding constraint, so the allocated $62.0 to ad_93 uses the available backup capacity. A balance of $63.0 remains held because no additional spend is available under the local ceilings.

### Case 365

> Fund ad_127 in Northeast (scope_877) with $160. Minimize cost per qualifying outcome using the retained order with featured creme bar definition. The current approval for ad_127 in Northeast is $160 (ad-limit_297). The local backup ceiling for ad_128 in Midwest is $80 (ad-limit_299). Cost per outcome was $4.79 for ad_127 versus $6.39 for ad_128. Both pass the 10% featured bar substitution rate limit (ad_127 6.38%, ad_128 7.59%). The more efficient placement uses the entire budget, leaving the approved backup unused.

> We allocate $160.00 to ad_127. On the primary cost per outcome measure, ad_127 is $4.79 per outcome compared with $6.39 per outcome for ad_128, so ad_127 is the lower-cost funded choice. For the funded placement, the confirmed featured bar substitution rate is 6.38% versus its limit of 10.0%, so it meets the limit. Limit ad-limit_297 for ad_127 in the Northeast market has the approval role with a $160.00 ceiling. Limit ad-limit_299 for ad_128 in the Midwest market has the backup role with a $80.00 ceiling. The binding constraint is the budget, and the allocated $160.00 exhausts the budget even though backup capacity for ad_128 is approved, leaving a $0.00 balance with no funds to fund the backup.

### Case 202

> Fund ad_09 in Twin Cities (scope_421) with $125. Maximize confirmed volume using the net fulfilled featured apple unit definition. The count for checkout starts is not reported. Starting checkout does not establish payment or fulfillment. ad_09 had 520 gross units ordered and 105 qualifying outcomes, while ad_11 had 360 gross units ordered and 75 qualifying outcomes. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted. Confirmed counts were 105 for ad_09 versus 75 for ad_11. Both pass the 6% late gift fulfillment rate limit (ad_09 3.85%, ad_11 4.17%).

> Fund ad_09 with $125. On the primary max confirmed outcomes measure, ad_09 has 105 qualifying outcomes compared with 75 for ad_11, so ad_09 is the funded choice. Its late gift fulfillment rate is 3.85%, which meets the limit of <= 6%. The early funnel stage, featured units ordered, counts gross featured units ordered: 520 for ad_09 and 360 for ad_11. The final outcome stage, net fulfilled featured apple unit, counts only individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted: 105 for ad_09 and 75 for ad_11. That qualification rule explains why gross orders and the final result disagree, as they measure different stages. For the unreported stage, checkout starts: not reported, so no comparison can be made for that stage.

### Case 604

> Fund ad_71 in Nashik (scope_644) with $150. Minimize cost per qualifying outcome using the verified eligible in store purchase definition. ad_72 had 200 directions taps and 30 qualifying outcomes, while ad_71 had 225 directions taps and 42 qualifying outcomes. Count one eligible paid parlour purchase per campaign code, verified by the store receipt. The signed review for ad_72 replaced 60 with 30 (outcome-report_2723 to outcome-report_2726). That moved ad_72 behind ad_71 on confirmed count. Cost per outcome was $5.51 for ad_72 versus $3.93 for ad_71. Both pass the 10% invalid campaign code rate limit (ad_72 8%, ad_71 6.67%).

> Fund ad_71 with $150 for the next placement. On the primary measure, cost per outcome, ad_71 is $3.93 compared with $5.51 for ad_72, so ad_71 gives the lower cost per verified outcome. For the funded ad_71 placement, the secondary invalid campaign code rate is 6.67%, which meets the limit of 10% or less. The funnel starts with parlour directions tap, an early sign of interest, and ends with verified eligible in store purchase, the final outcome. A purchase counts only under the qualification rule of one eligible paid parlour purchase per campaign code, verified by the store receipt, excluding repeat campaign code use, a wrong parlour, or a missing eligible receipt. That is why taps and final results disagree: ad_71 has 225 parlour directions tap events and 42 verified eligible in store purchase events, while ad_72 has 200 parlour directions tap events and 30 verified eligible in store purchase events, and only the final verified purchases count toward cost per outcome. For ad_72, the signed review in outcome-report_2726 replaced the earlier count of 60 in outcome-report_2723 with 30, which changed the ranking so ad_72 no longer leads ad_71 on final verified purchases.

### Case 272

> Fund ad_11 in Twin Cities (scope_463) with $125. Maximize confirmed volume using the net fulfilled featured apple unit definition. The count for checkout starts is not reported. Starting checkout does not establish payment or fulfillment. ad_09 had 624 gross units ordered and 143 qualifying outcomes, while ad_11 had 936 gross units ordered and 195 qualifying outcomes. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted. The signed review for ad_09 replaced 273 with 143 (outcome-report_2102 to outcome-report_2105). That moved ad_09 behind ad_11 on confirmed count. Confirmed counts were 143 for ad_09 versus 195 for ad_11. Both pass the 6% late gift fulfillment rate limit (ad_09 3.85%, ad_11 4.17%).

> Fund ad_11 with $125. On the primary metric max confirmed outcomes, ad_11 has 195 confirmed qualifying outcomes compared with 143 for ad_09, so ad_11 leads. For funded ad_11, the secondary metric late gift fulfillment rate is 4.17%, which meets the qualification rule of <= 6%, at or below the 6% limit. The early funnel stage featured units ordered counts gross featured units ordered: ad_09 has 624 and ad_11 has 936. The final stage net fulfilled featured apple unit counts individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted: ad_09 has 143 and ad_11 has 195, so the early gross counts are higher than the final net counts. checkout starts: not reported. For ad_09, the signed review in outcome-report_2105 replaced the earlier count of 273 in outcome-report_2102 with the new count of 143, which changed the ranking so ad_09 no longer leads ad_11.

## CSV SHA-256

- fd8c7f7 `c3d3b6f0bf46c5d3e25241be20fb39fe88b2ffa8ee8fddf053a28911dfea1f57`
- Writer run `e99cef8daf7e3686ee91bb86d9446241e6b6e0cfe24a592bcf85b0adb5ebe6f7`
