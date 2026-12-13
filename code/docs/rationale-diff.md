# Rationale review · 13 December 2026

Against the export from 669ef93, 168 rows changed and 332 stayed identical. All 500 allocation arrays, balances and decision metric arrays match byte for byte by case. The comparison uses parsed CSV cells before JSON decoding. Counts by column overlap.

| Field | Changed cases |
|---|---:|
| `evidence_refs_json` | 163 |
| `rationale` | 143 |
| `comparisons_json` | 13 |
| `creative_recommendations_json` | 7 |

## Cases by change

**Current approvals (34)**
62, 115, 148, 191, 290, 312, 335, 365, 367, 370, 385, 398, 400, 423, 436, 443, 462, 467, 468, 473, 480, 488, 492, 499, 514, 544, 557, 567, 574, 576, 589, 617, 622, 629

**Delivery breakdown (44)**
49, 90, 94, 117, 169, 173, 175, 178, 183, 208, 211, 213, 214, 215, 234, 255, 270, 289, 295, 297, 316, 340, 342, 351, 362, 372, 387, 434, 447, 450, 460, 464, 484, 491, 519, 538, 543, 547, 593, 602, 603, 608, 611, 624

**Funnel stages (12)**
65, 67, 135, 155, 199, 202, 272, 329, 339, 548, 554, 604

**Missing qualifying reports (38)**
46, 57, 73, 99, 133, 140, 142, 152, 198, 217, 240, 273, 274, 277, 285, 287, 288, 306, 314, 325, 336, 350, 354, 364, 413, 425, 448, 469, 483, 485, 502, 517, 534, 573, 582, 587, 606, 607

**Sampled video (40)**
71, 82, 126, 127, 138, 150, 165, 192, 216, 228, 236, 237, 246, 268, 313, 330, 334, 353, 376, 379, 386, 391, 394, 402, 404, 416, 426, 430, 435, 451, 456, 472, 536, 584, 585, 605, 612, 614, 627, 628

## Selected changes

The first paragraph in each pair is the previous wording. The second is the rerun. For video evidence the pair shows the inspection citation.

### Case 543

> Back ad_85 in scope_1003 (Hyderabad) for the next spend. Both ads delivered in scope_1003 at observed spend USD 761.2, but ad_85 recorded 152 qualifying first paid delivered eligible app order outcomes at confirmed cost per outcome USD 5.01, compared with ad_86 at 88 qualifying outcomes and USD 8.65. Both meet the secondary first order delivery failure rate limit <= 10 percent (ad_85: 7.38 percent; ad_86: 7.32 percent), so the deciding breakdown is ad-level primary efficiency within scope_1003 on the qualifying paid, delivered and eligible event, not the first app order started funnel count. ad_85 also holds the USD 120 allocation in scope_1003. This is observed delivery evidence, not a recorded trial, so it supports booking priority for ad_85 without proving the ad alone caused the difference.

> Fund ad_85 in Hyderabad (scope_1003) with $120. Minimize cost per qualifying outcome using the first paid delivered eligible app order definition. The ranking reverses by operating system on cost per qualifying outcome. On Hyderabad iOS (eligible), ad_85 at $5.01 beats ad_86 at $8.65. On Hyderabad Android (ineligible), ad_86 at $4.14 beats ad_85 at $9.52. Both pass the 10% first order delivery failure rate limit (ad_85 7.38%, ad_86 7.32%).

### Case 94

> Back the next spend for ad_71 in scope_692 (Nashik), with the supplied allocation of 150 USD. Its qualified delivery has cost per outcome 7.04 USD from 70 verified eligible in store purchase on spend USD 492.75, compared with ad_72 in scope_690 (Parbhani) at 12.32 USD from 40. Both meet the invalid campaign code rate limit of 10 percent (7.84 percent for ad_71 and 8.14 percent for ad_72), so the secondary check does not disqualify either and primary efficiency decides. The breakdown that matters is by scope and ad variant on the qualifying verified purchase, not the parlour directions tap funnel count.

> Fund ad_71 in Nashik (scope_692) with $150. Minimize cost per qualifying outcome using the verified eligible in store purchase definition. The ranking reverses by device on cost per qualifying outcome. On desktop, ad_71 in Nashik at $7.04 (eligible) beats ad_72 in Parbhani at $12.32 (eligible). On mobile, ad_72 in Parbhani at $6.16 (ineligible) beats ad_71 in Nashik at $8.96 (ineligible). The ads ran in different markets, so this comparison cannot isolate a creative effect. Both pass the 10% invalid campaign code rate limit (ad_72 8.14%, ad_71 7.84%).

### Case 213

> Back ad_58 in scope_774 for the next 135 USD spend. Its confirmed cost per outcome is 3.67 USD versus 6.33 USD for ad_61, based on the qualifying first confirmed two channel cross post outcome. Both ads meet the secondary limit, at 9.71 percent and 10.53 percent against 12 percent, so primary efficiency decides. The announcement scheduled funnel counts matter only as the denominator for the secondary rate; a workspace qualifies only once its first announcement is confirmed live on both assigned channels, so judge efficiency on the confirmed cross-post outcome, not funnel volume alone.

> Fund ad_58 in US Eastern (scope_774) with $135. Minimize cost per qualifying outcome using the first confirmed two channel cross post definition. The ranking reverses by placement on cost per qualifying outcome. On US Eastern onboarding after channel connection (eligible), ad_58 at $3.67 beats ad_61 at $6.33. On US Eastern dashboard before channel connection (ineligible), ad_61 at $3.03 beats ad_58 at $6.97. Both pass the 12% two channel publication failure rate limit (ad_58 9.71%, ad_61 10.53%).

### Case 289

> Next spend is backed by ad_136 in scope_822 (desktop), not by a pooled ad ranking. The scope breakdown matters because the ranking reverses by device: in scope_821 (mobile) ad_135 cost per outcome is 3.73 USD versus ad_136 at 6.22 USD, while in scope_822 (desktop) ad_136 is 3.11 USD versus ad_135 at 6.78 USD. All deliveries meet the secondary limit, including ad_136 in scope_822 at 9.41 percent, so cost per outcome within the funded scope decides. scope_821 has max spend USD 0, while scope_822 aligns with the 125 USD allocation to ad_136. Pooling across scopes would mask the reversal and misdirect booking.

> Fund ad_136 in Northeast (scope_822) with $125. Minimize cost per qualifying outcome using the first submitted review of passing agent change definition. The ranking reverses by device on cost per qualifying outcome. On Northeast desktop (web) (eligible), ad_136 at $3.11 beats ad_135 at $6.78. On Northeast mobile (iOS) (eligible with a $0 cap), ad_135 at $3.73 beats ad_136 at $6.22. Both pass the 12% first exercise test failure rate limit (ad_135 9.84%, ad_136 9.41%).

### Case 582

> delivery_2331 is not a usable benchmark: scope_1346 is eligible 0 and its outcomes show outbound click 1004 with 0 verified eligible in store purchase, so clicks do not prove receipt-verified purchases. For verified purchases, follow today's allocation to ad_72 in scope_1347 (Parbhani) at USD 150: cost per outcome 5.63 USD with 60 qualifying outcomes, and secondary-report_2344 invalid campaign code rate 7.5 percent (12/160) within the 10 percent limit. Separately, ad_71 in scope_1348 (Nashik) has cost per outcome 7.68 USD with 44 qualifying outcomes, and secondary-report_2345 invalid campaign code rate 7.69 percent (20/260) within the 10 percent limit, but it has no allocation today.

> Fund ad_72 in Parbhani (scope_1347) with $150. Minimize cost per qualifying outcome using the verified eligible in store purchase definition. delivery_2331 is ineligible and reports only 1004 outbound clicks. The qualifying count is not reported, so this delivery cannot benchmark the goal. Cost per outcome was $5.63 for ad_72 versus $7.68 for ad_71. Both pass the 10% invalid campaign code rate limit (ad_72 7.5%, ad_71 7.69%).

### Case 274

> delivery_2132 is not a usable benchmark for verified eligible kit requests: it is in scope_1201 (eligible 0), reports outbound click 1180 only, and has 0 confirmed eligible kit request outcomes, so outbound engagement does not count as the qualifying event. In eligible scope_1202, ad_01 has 80 confirmed eligible kit request outcomes at 6.3 USD cost per outcome, with kit eligibility rejection rate 9.09 percent (<= 12 percent); ad_05 has 60 confirmed eligible kit request outcomes at 8.4 USD cost per outcome, with kit eligibility rejection rate 9.23 percent (<= 12 percent). Spend the allocated 120 USD on ad_01 in scope_1202.

> Fund ad_01 in New York City (scope_1202) with $120. Minimize cost per qualifying outcome using the confirmed eligible kit request definition. delivery_2132 is ineligible and reports only 1180 outbound clicks. The qualifying count is not reported, so this delivery cannot benchmark the goal. Cost per outcome was $6.30 for ad_01 versus $8.40 for ad_05. Both pass the 12% kit eligibility rejection rate limit (ad_01 9.09%, ad_05 9.23%).

### Case 423

> Use only the USD 70 allocated today to ad_64 in scope_909 for an eligible attributed first app open following a new install attributed to the ad. ad_63 in scope_908 recorded 126 qualifying outcomes and ad_64 in scope_909 recorded 90, each separately confirmed, but ad_63 has no allocation today and local availability cannot be transferred. The install eligibility rejection rate checks separately meet the limit for ad_63 at 2.54 percent and for ad_64 at 1.92 percent, so they do not block the allocated ad_64 spend.

> Fund ad_64 in designated area B (scope_909) with $70. Minimize cost per qualifying outcome using the eligible attributed first app open definition. The current approval for ad_63 in designated area A is $0 (ad-limit_335). The local backup ceiling for ad_64 in designated area B is $70 (ad-limit_337). Cost per outcome was $3.86 for ad_63 versus $5.40 for ad_64. Both pass the 5% install eligibility rejection rate limit (ad_63 2.54%, ad_64 1.92%). Hold $70 because both local ceilings are exhausted.

### Case 514

> Use the today allocation of 62 USD for ad_93 in scope_983 in New York for retained eligible air monarch iv order outcomes. The allocation is within the balance of 63 USD and the scope_983 max spend USD of 80 USD. For ad_93, cost per outcome is 6.15 USD confirmed on 132 qualifying outcomes, and eligible air monarch iv return rate is 7.64 percent, meeting the 10 percent limit. Separately, ad_92 in scope_982 in California shows cost per outcome 4.1 USD on 198 qualifying outcomes and a return rate of 7.41 percent meeting the limit, but it has no allocation today and local availability cannot be transferred between scopes, so that spend is not usable here. Placed orders do not count; only retained eligible orders count. No extra amount is claimed from local backup capacity, as no figure is supplied for it.

> Fund ad_93 in New York (scope_983) with $62. Minimize cost per qualifying outcome using the retained eligible air monarch iv order definition. The current approval for ad_92 in California is $0 (ad-limit_401). The local backup ceiling for ad_93 in New York is $62 (ad-limit_403). Cost per outcome was $4.10 for ad_92 versus $6.15 for ad_93. Both pass the 10% eligible air monarch iv return rate limit (ad_92 7.41%, ad_93 7.64%). Hold $63 because both local ceilings are exhausted.

### Case 365

> Use the allocated 160 USD for ad_127 in scope_877 (Northeast) for retained order with featured creme bar. ad_127 historically delivered 336 qualifying outcomes at 4.79 USD cost per outcome, with featured bar substitution rate 6.38 percent, within the 10 percent limit. ad_128 in scope_878 (Midwest) also met the limit separately at 7.59 percent, but it has no allocation today and local retailer availability cannot be transferred, so that spend is not usable today. The two scopes differ by region and device, so do not pool them or treat the comparison as a clean ad effect; book only on retained outcomes, not featured bar order placed.

> Fund ad_127 in Northeast (scope_877) with $160. Minimize cost per qualifying outcome using the retained order with featured creme bar definition. The current approval for ad_127 in Northeast is $160 (ad-limit_297). The local backup ceiling for ad_128 in Midwest is $80 (ad-limit_299). Cost per outcome was $4.79 for ad_127 versus $6.39 for ad_128. Both pass the 10% featured bar substitution rate limit (ad_127 6.38%, ad_128 7.59%). The more efficient placement uses the entire budget, leaving the approved backup unused.

### Case 202

> Place the next 125 USD in scope_421 on ad_09, per today's allocation. Gross featured units ordered (ad_09 520, ad_11 360) is an earlier funnel stage, while the qualifying result counts only paid, fulfilled featured Apple units with canceled or returned units deducted: ad_09 105 versus ad_11 75. Higher clicks for ad_11 did not translate into more net fulfilled units, so clicks and gross orders do not prove sales. Both ads meet the late gift fulfillment rate limit of <=6% (ad_09 3.85%, ad_11 4.17%), so the secondary check does not block ad_09. This is a delivery comparison across different ads, not a controlled trial, so attribution is limited, but on the confirmed net outcome ad_09 is the booking choice.

> Fund ad_09 in Twin Cities (scope_421) with $125. Maximize confirmed volume using the net fulfilled featured apple unit definition. The count for checkout starts is not reported. Starting checkout does not establish payment or fulfillment. ad_09 had 520 gross units ordered and 105 qualifying outcomes, while ad_11 had 360 gross units ordered and 75 qualifying outcomes. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted. Confirmed counts were 105 for ad_09 versus 75 for ad_11. Both pass the 6% late gift fulfillment rate limit (ad_09 3.85%, ad_11 4.17%).

### Case 339

> Playset orders placed is a funnel event, not the qualifying result. The qualifying result counts retained eligible playset order: ad_50 has 1703 placed and 390 retained, with confirmed net value 8771.85 USD; ad_51 has 1125 placed and 300 retained, with confirmed net value 6431.85 USD. The supplied records do not attribute why placed orders did not become retained eligible orders, and there is no recorded trial, so this is an observed delivery comparison rather than causal attribution. Safety checks are separate: ad_50 late gift delivery rate is 5.34 percent and ad_51 is 5.33 percent, each meets limit true against the 8 percent limit. Put the next 125 USD allocation to ad_50 in scope_498, matching the supplied allocation.

> Fund ad_50 in Northeast (scope_498) with $125. Maximize net contribution using the retained eligible playset order definition. The count for carts is not reported. Adding an item to a cart does not establish a paid or retained order. ad_50 had 1703 playset orders placed and 390 qualifying outcomes, while ad_51 had 1125 playset orders placed and 300 qualifying outcomes. Count paid, fulfilled orders for eligible playsets that customers keep through the return window. Net value was $8771.85 for ad_50 versus $6431.85 for ad_51. Both pass the 8% late gift delivery rate limit (ad_50 5.34%, ad_51 5.33%).

### Case 604

> Parlour directions taps are a funnel step, not the success event. The final result counts only verified eligible in store purchase, one eligible paid purchase per campaign code verified by receipt, so taps can exceed purchases without contradiction. On that confirmed basis, ad_71 in scope_644 has cost per outcome 3.93 USD with 42 qualifying outcomes and invalid campaign code rate 6.67 percent, meeting the 10 percent limit; ad_72 in scope_643 has 5.51 USD with 30 qualifying outcomes and 8 percent, also meeting the limit. The scopes differ by region and device, so this is a booking comparison across markets, not proof that copy alone caused the difference. Place the next 150 USD with ad_71 in scope_644, as allocated.

> Fund ad_71 in Nashik (scope_644) with $150. Minimize cost per qualifying outcome using the verified eligible in store purchase definition. ad_72 had 200 directions taps and 30 qualifying outcomes, while ad_71 had 225 directions taps and 42 qualifying outcomes. Count one eligible paid parlour purchase per campaign code, verified by the store receipt. The signed review for ad_72 replaced 60 with 30 (outcome-report_2723 to outcome-report_2726). That moved ad_72 behind ad_71 on confirmed count. Cost per outcome was $5.51 for ad_72 versus $3.93 for ad_71. Both pass the 10% invalid campaign code rate limit (ad_72 8%, ad_71 6.67%).

### Case 272

> Earlier funnel activity and gross featured units ordered are not the success event. The confirmed result counts net fulfilled featured apple unit: individual featured Apple units paid for and fulfilled, with canceled or returned units deducted. That gives ad_09: 624 gross versus 143 confirmed, and ad_11: 936 gross versus 195 confirmed, explaining the disagreement. Both meet the secondary late gift fulfillment rate limit 6 (ad_09: 3.85; ad_11: 4.17). At the same supplied spend USD 1718.73, ad_11 has the higher confirmed qualifying count and is the funded allocation in scope_463. Put the next $125 to ad_11 in scope_463.

> Fund ad_11 in Twin Cities (scope_463) with $125. Maximize confirmed volume using the net fulfilled featured apple unit definition. The count for checkout starts is not reported. Starting checkout does not establish payment or fulfillment. ad_09 had 624 gross units ordered and 143 qualifying outcomes, while ad_11 had 936 gross units ordered and 195 qualifying outcomes. Count individual featured Apple units that were paid for and fulfilled, with canceled or returned units deducted. The signed review for ad_09 replaced 273 with 143 (outcome-report_2102 to outcome-report_2105). That moved ad_09 behind ad_11 on confirmed count. Confirmed counts were 143 for ad_09 versus 195 for ad_11. Both pass the 6% late gift fulfillment rate limit (ad_09 3.85%, ad_11 4.17%).

### Case 150

> Visual inspection (asset1.inspection2 [0,30016)ms, sampled frames only): «Last frame: box centered in middle panel, appears fully visible (~0% cropped). Legible on box: 'Sylvanian Families'; smaller text uncertain. Above box: 'Red Roof Country Home Gift Set...' Roof red. No retailer/location signage sighted in samples; unknown beyond.»

> Visual inspection (asset1.inspection2 [0,30016)ms, sampled frames only): «Last frame: box centered in middle panel, appears fully visible (~0% cropped). Legible on box: 'Sylvanian Families'; smaller text uncertain. Above box: 'Red Roof Country Home Gift Set...' Roof red. […] unknown beyond.»

### Case 258

> Visual inspection (asset1.inspection2 [0,25920)ms, sampled frames only): «Sampled order: 'Payment page'/'After payment' 'Choose existing or add new'; '+ Add new product', 'Lora.app $15.00 USD'; 'Lora.app $15.00' 'Buy', 'Create link'; 'Payment Received! 2 minutes ago', '2 hours ago'. URL/test-mode unknown sampled.»

> Visual inspection (asset1.inspection2 [0,25920)ms, sampled frames only): «Sampled order: 'Payment page'/'After payment' 'Choose existing or add new'; '+ Add new product', 'Lora.app $15.00 USD'; 'Lora.app $15.00' 'Buy', 'Create link'; 'Payment Received! 2 minutes ago', '2 hours ago'. URL/test-mode unknown sampled.»

This case already had the same observation in the baseline.

### Case 456

> Only ad_194 can go live today for this placement because its played 00:09.147–00:10.789 segment shows a Fold8 screen explicitly labeled Quick Share, meeting the placement requirement. ad_195 cannot be booked for this placement despite its lower cost per outcome because its played footage had no labeled Fold8 screen and failed approval, so its observed advantage cannot be used and cannot be attributed to the planned presentation change. Follow up on ad_194 keeping the approved cue, audience, placement, offer, destination and CTA fixed and varying only one copy edit.

> Only ad_194 can go live today for this placement because its played 00:09.147–00:10.789 segment shows a Fold8 screen explicitly labeled Quick Share, meeting the placement requirement. ad_195 cannot be booked for this placement despite its lower cost per outcome because the sample of the played footage does not confirm a labeled Fold8 screen and failed approval, so its observed advantage cannot be used and cannot be attributed to the planned presentation change. Follow up on ad_194 keeping the approved cue, audience, placement, offer, destination and CTA fixed and varying only one copy edit.

## CSV fingerprints

- 669ef93 `86d6d769735d17e252dd8b38f1a2cf1a9ca342ec8dae613ae031fb7355fab93a`
- Rerun `c3d3b6f0bf46c5d3e25241be20fb39fe88b2ffa8ee8fddf053a28911dfea1f57`
