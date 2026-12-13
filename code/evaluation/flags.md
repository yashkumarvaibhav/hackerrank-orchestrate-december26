# Scored cases flagged for review

Each entry shows the exported rationale, the booking checked against the request, and the original reasons for every flagged axis. The reasons can be wrong. Historical delivery spend is separate from the new allocation. No answers were edited.

**cross-family (Gemini) · 65 flagged**

[case_44](#case_44), [case_89](#case_89), [case_102](#case_102), [case_138](#case_138), [case_158](#case_158), [case_177](#case_177), [case_182](#case_182), [case_232](#case_232), [case_240](#case_240), [case_247](#case_247), [case_254](#case_254), [case_261](#case_261), [case_270](#case_270), [case_281](#case_281), [case_299](#case_299), [case_302](#case_302), [case_307](#case_307), [case_315](#case_315), [case_327](#case_327), [case_330](#case_330), [case_334](#case_334), [case_340](#case_340), [case_346](#case_346), [case_352](#case_352), [case_366](#case_366), [case_367](#case_367), [case_400](#case_400), [case_414](#case_414), [case_416](#case_416), [case_418](#case_418), [case_422](#case_422), [case_425](#case_425), [case_426](#case_426), [case_432](#case_432), [case_433](#case_433), [case_441](#case_441), [case_443](#case_443), [case_444](#case_444), [case_446](#case_446), [case_452](#case_452), [case_459](#case_459), [case_463](#case_463), [case_468](#case_468), [case_472](#case_472), [case_482](#case_482), [case_483](#case_483), [case_488](#case_488), [case_505](#case_505), [case_512](#case_512), [case_514](#case_514), [case_518](#case_518), [case_526](#case_526), [case_529](#case_529), [case_534](#case_534), [case_537](#case_537), [case_544](#case_544), [case_545](#case_545), [case_546](#case_546), [case_548](#case_548), [case_552](#case_552), [case_555](#case_555), [case_559](#case_559), [case_567](#case_567), [case_568](#case_568), [case_571](#case_571)

**same-family (Meta) · 0 flagged**

None.

## case_44

Final writer `muse-ember-1.1` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_50 $125. It gives $3624.9 from 200 retained eligible playset orders at $22 each, above ad_51 at $3224.9 from 160 at $25. Both meet the 8% service limit, at 4.29% late gift delivery for ad_50 and 4.84% for ad_51.

**Booking check** Budget USD 125, held 0.00. ad_50 / scope_1380 gets 125 (scope cap 125).

- **Reasoning** The answer addresses the product selection and contribution calculations, but miscalculates the comparative net values or applies incorrect optimization given ad_51's higher unit value.
- **Decision** The decision allocates the remaining $125 budget to ad_50, but ad_51 yields higher total net value when applying the stated contributions ($22 vs $25) to the outcome counts.

## case_89

Final writer `muse-ember-1.1` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_33 $150 in Mumbai. Do not apply the opening-line edit; the eligible case return rate is pending until 2026-05-19. After the 2026-05-18 deadline, the secondary limit is unconfirmed despite treatment leading on cost per outcome.

**Booking check** Budget USD 150, held 0.00. ad_33 / scope_154 gets 150 (scope cap 150).

- **Evidence** Secondary-report_655 shows denominator 522 which contradicts the answer's claim that the denominator was not yet reported.

## case_102

Final writer `muse-ember-1.1` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_13 $130 today before the booking deadline. It has 22 qualifying first fulfilled orders at $3.36 each, above the 11-outcome minimum. ad_12 also qualifies but costs $5.69 each, so ad_13 is cheaper.

**Booking check** Budget USD 130, held 0.00. ad_13 / scope_361 gets 130 (scope cap 130).

- **Evidence** The limit record ad-limit_78 specifies a max spend of $65 for ad_12/line, and the requested allocation violates this active spending ceiling.
- **Reasoning** The answer ignores the enforceable max spend ceiling set in ad-limit_78, leading to an over-allocation on the specified line.
- **Decision** Allocating $130 to ad_13 exceeds the active $65 ceiling limit defined in ad-limit_78 for that delivery line.

## case_138

Final writer `muse-ember-1.1` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_21 $58, ad_23 $77, hold $46. ad_21 costs $4.67 and ad_23 $6.22 per confirmed eligible gift claim, both under the 8% rejected claim limit. London video test is $23 per arm with $0 setup, $46 total, so both arms can settle by 2026-12-13.

**Booking check** Budget USD 181, held 46.00. ad_21 / scope_295 gets 58 (scope cap 76) (ad-limit_22 cap 58). ad_23 / scope_296 gets 77 (scope cap 77).

- **Evidence** Ad_23 is marked as failing placement requirements in the source text yet was allocated budget in scope_296 incorrectly.
- **Reasoning** The answer failed to adhere to placement clearance rules and allocated funds to an unapproved creative variant.
- **Decision** Ad_23 failed approval for scope_295 due to lack of the required window booth/counter, and spending exceeds scope limits.

## case_158

Final writer `muse-ember-1.1` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_123 $155. It delivers 220 retained eligible orders worth $3843.07, ahead of ad_124 at 176 orders and $3403.07 despite its $25 vs $22 per unit. Both stay under the 8% return limit, at 5.13% and 4.17%.

**Booking check** Budget USD 155, held 0.00. ad_123 / scope_1387 gets 155 (scope cap 155).

- **Reasoning** The rationale incorrectly calculates total net value to favor ad_123, ignoring the explicit prompt rule to use signed contribution per qualifying unit ($22 for ad_123, $25 for ad_124).
- **Decision** The decision allocates the budget to ad_124 instead of ad_123, as ad_124 yields a higher contribution per unit ($25 vs $22) meeting net value optimization requirements.

## case_177

Final writer `muse-ember-1.1` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_50 $125 in scope_408. It has 22 confirmed retained eligible playset orders, above the 11 minimum, with $452.32 net value and 6.06% late gift delivery under the 8% limit. ad_51 also has 13 orders and $218.32, but ad_50 has more net value.

**Booking check** Budget USD 125, held 0.00. ad_50 / scope_408 gets 125 (scope cap 125).

- **Evidence** The rationale claims an invented minimum of 11 outcomes not present in the brief, records, or request.
- **Reasoning** The answer fails to incorporate the ad spend limit from ad-limit_89 restricting ad_51 to $62.
- **Decision** The allocation of $125 to ad_50 exceeds the remaining budget capacity since ad_51 has a strict spend ceiling of $62 under ad-limit_89, making a single $125 commitment invalid.

## case_182

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_54 $60 and ad_55 $73 with $63 held. Test unchanged ad_54 against ad_54 with concrete cost-ownership example, switching only if cost per outcome improves within no-show limit. $60 fits $63 leaving $3, due 2026-01-17 with no review date.

**Booking check** Budget USD 196, held 63.00. ad_54 / scope_307 gets 60 (scope cap 98) (ad-limit_40 cap 60). ad_55 / scope_308 gets 73 (scope cap 73).

- **Decision** Allocations respect caps and comparison constraints, but ad_55 in scope_307 violates the secondary no-show limit.

## case_232

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_101 $67 with $68 held. Cannot revise yet because delivery_983 is pending until 2026-07-25 with settled count null, not zero. Both ads meet the 8% limit with 5.56% and 5.94% cancellation rates.

**Booking check** Budget USD 135, held 68.00. ad_101 / scope_440 gets 67 (scope cap 135) (ad-limit_93 cap 67).

- **Decision** The decision violates the budget limit of $135 and decision deadline of 2026-07-24 by allocating funds beyond current limits and improperly postponing action past the required decision window.

## case_240

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_135 $125. It costs $5.6 per first submitted review vs $7.09 for ad_136. delivery_2106 covers scope_1183 not scope_1184 with 168 and 3096 funnel counts and no qualifying count.

**Booking check** Budget USD 125, held 0.00. ad_135 / scope_1184 gets 125 (scope cap 125).

- **Decision** Total budget is exceeded by allocating $125 when historical spend already consumed $851.20 and the request budget is $125. Wait, total campaign spend exceeded 660, making allocation invalid.

## case_247

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_132 $107 in Texas with $13 held. It projects 17 first verified publishes versus 12 for ad_131. Both stay eligible at 7.04% versus 7.92% failure so eligibility does not change ranking.

**Booking check** Budget USD 120, held 13.00. ad_132 / scope_451 gets 107 (scope cap 120) (ad-limit_733 cap 107).

- **Decision** The total campaign budget is $120, but the allocation of $107 for ad_132 plus the unallocated budget of $13 exceeds the remaining available funds against the limit or breaches proper budgeting rules.

## case_254

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_128 $80 in scope_454 with $80 held unallocated. It has 13 confirmed retained orders with featured Creme Bar meeting the 11 minimum. ad_127 has no confirmed outcomes with its outcome pending until 2026-05-10 after the 2026-05-09 deadline.

**Booking check** Budget USD 160, held 80.00. ad_128 / scope_454 gets 80 (ad-limit_97 cap 80).

- **Evidence** The rationale incorrectly claims a minimum of 11 outcomes is required to fund an option; the request specifies this as a threshold for funding, not a requirement for all allocations.
- **Reasoning** The answer fails to provide a plan for the full $160 requested, leaving half the budget unallocated without justification.
- **Decision** The decision to allocate $80 to ad_128 is correct based on the 11-outcome threshold, but the remaining $80 is unallocated despite the request to commit the full $160.

## case_261

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_05 $60 and $35 in each market with $25 held. It delivers 105 confirmed kit requests at $3.13 beating 75 at $4.38 in the same market. The other version misses on confirmed count after fulfillment confirms it once.

**Booking check** Budget USD 120, held 25.00. ad_05 / scope_804 gets 60 (scope cap 60) (ad-limit_235 cap 60). ad_05 / scope_805 gets 35 (scope cap 35).

- **Evidence** The rationale incorrectly claims $25 is held; however, the total budget requested is $120, and the proposed allocations ($60+$35=$95) leave $25, but the scopes restrict total spend to $60 and $35 respectively.
- **Reasoning** The reasoning fails to account for the hard spending caps per scope (scope_804: $60, scope_805: $35) and incorrectly suggests additional funding is possible within those specific market constraints.
- **Decision** The allocation exceeds the individual market caps defined in the scopes (scope_804: $60, scope_805: $35). The proposed $60 and $35 allocations are at the limit, leaving no room for additional funding.

## case_270

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_102 $135 in Los Angeles. By device, ad_102 wins on mobile at $8.92 and ad_101 wins on desktop at $7.04. The mobile $8.92 beats $19.12 with a $135 cap, while desktop history has a $0 cap.

**Booking check** Budget USD 135, held 0.00. ad_102 / scope_812 gets 135 (scope cap 135).

- **Evidence** The records show $936.88 spent per delivery, which contradicts the campaign's total budget of $480.00.
- **Reasoning** The answer fails to address the budget discrepancy and incorrectly claims the $135 allocation is supported by the provided records, which show significantly higher spend already occurred.
- **Decision** The allocation of $135 to ad_102 in scope_812 is invalid because the total campaign budget is $480, and the provided records show $936.88 was already spent per delivery, exceeding the total budget.

## case_281

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_136 $62 in scope_469 with $63 held. ad_135 settled at zero reviews so we can run one follow-up test with unchanged control. The West Coast delivery stays separate and ad_135 gets no rollout money.

**Booking check** Budget USD 125, held 63.00. ad_136 / scope_469 gets 62 (ad-limit_100 cap 62).

- **Evidence** The rationale claims $63 is held, but the request specifies a total budget of $660 with $963.12 already spent across deliveries, indicating the campaign is over budget.
- **Reasoning** The answer fails to address the campaign's total budget deficit and provides an incorrect calculation of available funds for the proposed follow-up test.
- **Decision** The allocation of $62 to ad_136 exceeds the remaining campaign budget of $125 when considering the total spend already incurred, and the proposal lacks a clear funding source for the test.

## case_299

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_135 $125 in scope_478. It costs $4.47 per review versus $5.78 for ad_136 with 154 versus 119 reviews. Both meet the 12% failure limit with ad_135 at 12% and ad_136 at 10%.

**Booking check** Budget USD 125, held 0.00. ad_135 / scope_478 gets 125 (scope cap 125).

- **Evidence** The provided delivery records (delivery_1042, delivery_1043) confirm spend of $688.24 each, which exceeds the total campaign budget of $660 stated in the brief.
- **Reasoning** The answer fails to account for the fact that the campaign is already over-budget, making the requested $125 allocation invalid.
- **Decision** The campaign budget is $660, but the provided delivery reports show $688.24 has already been spent per ad, exceeding the total budget. No further funds should be allocated.

## case_302

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_117 $150. It costs $10.67 per order with 84 kept orders versus $6.1 with 147 for ad_181. The return rate stays pending past the deadline so the 10% limit cannot be confirmed.

**Booking check** Budget USD 150, held 0.00. ad_117 / scope_229 gets 150 (scope cap 150).

- **Reasoning** The answer correctly identifies that the return rate is pending and limit compliance cannot be confirmed, but it incorrectly proposes funding ad_117 with the remaining budget despite the test being inconclusive.
- **Decision** The treatment arm's secondary metric (return rate) is pending until 2026-07-21, which is after the decision deadline of 2026-07-20. Compliance with the 10% limit cannot be confirmed.

## case_307

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_42 $151 in scope_480 as a complete block. $9 stays held. It is projected to deliver 18 retained eligible fold8 switcher order outcomes versus 13 for ad_41 and its return rate meets the limit.

**Booking check** Budget USD 160, held 9.00. ad_42 / scope_480 gets 151 (scope cap 160) (ad-limit_718 cap 151).

- **Evidence** The evidence provided correctly identifies the booking costs and secondary metrics, but the rationale miscalculates the projected outcomes based on the provided formula.
- **Decision** The decision to fund ad_42 is correct as it is within the budget and meets the secondary metric limit, but the projected outcome calculation is mathematically incorrect.

## case_315

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_117 $150 today. It has 20 kept Soundgear Clips orders above the 9 needed at $4.26 per order. ad_118 also passes with 11 kept orders but costs $7.74 each so it loses on cost.

**Booking check** Budget USD 150, held 0.00. ad_117 / scope_487 gets 150 (scope cap 150).

- **Reasoning** The answer fails to account for the $85.12 already spent in scope_487, making the proposed $150 allocation for ad_117 exceed the scope's maximum spend limit.
- **Decision** The allocation of $150 to ad_117 exceeds the remaining budget capacity for scope_487, which is capped at $150 total and has already spent $85.12.

## case_327

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_86 $60 with $60 held unallocated. It has 13 confirmed first paid delivered eligible app orders meeting the required 11. ad_85 is not funded because its qualifying outcome is pending until 2026-11-21, after the 2026-11-20 deadline.

**Booking check** Budget USD 120, held 60.00. ad_86 / scope_492 gets 60 (scope cap 120) (ad-limit_104 cap 60).

- **Reasoning** The answer fails to address the full $120 budget request, leaving $60 unallocated without justification for why the remaining funds cannot be utilized.
- **Decision** The allocation of $60 to ad_86 is correct based on the $60 limit in ad-limit_104, but the remaining $60 is unallocated despite the $120 budget request.

## case_330

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_21 $67 in Greater London and ad_23 $35 in West Midlands, holding $33. ad_21 costs $6.47 per confirmed gift versus $11.32 for ad_23. The deck's 140 is not confirmed, only 80 counts.

**Booking check** Budget USD 135, held 33.00. ad_21 / scope_848 gets 67 (scope cap 67) (ad-limit_278 cap 67). ad_23 / scope_849 gets 35 (scope cap 35).

- **Evidence** The rationale incorrectly claims $33 remains unallocated; $67 + $35 = $102, leaving $33 from the $135 budget, but the allocation logic ignores the scope-specific spending caps.
- **Reasoning** The reasoning fails to address the secondary metric (rejected_eligible_area_claim_rate) for the chosen allocations and incorrectly calculates the total budget usage against the provided $135 request.
- **Decision** The allocation exceeds the total budget of $135 and ignores the specific max_spend_usd limits defined in the scope records for scope_848 ($67) and scope_849 ($35).

## case_334

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_23 $67 in Greater London and $35 in West Midlands. Hold $33. It drove 182 confirmed claims at $6.15, while the deck's 182 for ad_21 were not confirmed and ad_21 only has 104 at $10.76.

**Booking check** Budget USD 135, held 33.00. ad_23 / scope_850 gets 67 (scope cap 67) (ad-limit_281 cap 67). ad_23 / scope_851 gets 35 (scope cap 35).

- **Evidence** The evidence correctly identifies the delivery records and outcome reports, but the proposed spend ignores the explicit max_spend_usd constraints defined in the limits and scopes.
- **Reasoning** The answer fails to respect the mandatory spending caps defined in the provided limits for the specified scopes, despite correctly identifying performance metrics.
- **Decision** The proposed allocations exceed the individual ad-limit_280 and ad-limit_281 caps of $67.00 for scope_850 and the $35.00 cap for scope_851.

## case_340

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_113 $145 in Northeast for next spend. It wins on mobile at $5.94 per verified project versus $10.26 for ad_114. The ranking reverses by device with ad_114 winning on desktop.

**Booking check** Budget USD 145, held 0.00. ad_113 / scope_854 gets 145 (scope cap 145).

- **Evidence** The evidence claims a $145 cap for ad_113 and ad_114 in scope_854, but the delivery records show $902.96 has already been spent on each ad variant.
- **Reasoning** The answer fails to account for the fact that the campaign budget is already exhausted and incorrectly proposes additional spending.
- **Decision** The allocation of $145 to ad_113 in scope_854 exceeds the total campaign budget of $600, which has already been fully spent ($902.96 per delivery).

## case_346

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_93 $125 in California. It projects $396.85 from 21 qualifying orders due to higher contribution per order. ad_92 projects $289.4 from 28 orders and both clear the 10% return ceiling.

**Booking check** Budget USD 125, held 0.00. ad_93 / scope_504 gets 125 (scope cap 125) (ad-limit_754 cap 125).

- **Reasoning** The rationale correctly identifies the higher contribution per order for ad_93 and confirms both ads meet the return rate limit, though it misstates the projected qualifying outcome count.

## case_352

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_28 $69 in Dallas–Fort Worth and ad_29 $75 in Houston with $71 held. Both pass at 7.55% and 7.84% for $3.58 and $4.43 while $2.82 fails at 13.11%. Dallas–Fort Worth would not finish by 2026-03-15 though $64 fits $71.

**Booking check** Budget USD 215, held 71.00. ad_28 / scope_299 gets 69 (scope cap 114) (ad-limit_28 cap 69). ad_29 / scope_300 gets 75 (scope cap 75).

- **Evidence** The rationale incorrectly states ad_29 fails the secondary limit in scope_300 (7.84% &lt;= 10%), contradicting secondary-report_838.
- **Reasoning** The answer fails to correctly calculate the remaining budget for the test slot and misinterprets the secondary metric performance for ad_29 in Houston.
- **Decision** The allocation exceeds the $69 limit for ad_28 in scope_299 (ad-limit_28) and ignores the $114 cap for scope_299, while the rationale incorrectly claims ad_29 fails in scope_300.

## case_366

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_29 $72 with $73 held. ad_28 cannot revise yet because its four-line outcome is pending until 2026-03-16, not a settled zero. ad_29 is confirmed at 60 for $10.26 per outcome so it keeps today's spend.

**Booking check** Budget USD 145, held 73.00. ad_29 / scope_517 gets 72 (ad-limit_106 cap 72).

- **Decision** The decision to hold budget for ad_29 is correct, but the allocation of $72 exceeds the remaining campaign budget of $145 when considering the total spend.

## case_367

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_12 $65 in Boston. Hold $65 remains because no further spend is allowed after this allocation. ad-limit_301 approves $0 in Seattle so local caps bind and ad-limit_303 caps Boston at $65.

**Booking check** Budget USD 130, held 65.00. ad_12 / scope_880 gets 65 (scope cap 130) (ad-limit_303 cap 65).

- **Evidence** The evidence correctly cites ad-limit_301 and ad-limit_303, but the claim that $65 remains unallocated is contradicted by the total budget of $130 and the $65 allocation.
- **Reasoning** The answer fails to account for the total budget of $130 provided in the request, incorrectly stating $65 is unallocated after the $65 spend.
- **Decision** The allocation of $65 to ad_12 is correct based on the $65 limit in ad-limit_303, but the unallocated budget is incorrectly reported as $65 instead of $0.

## case_400

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_46 $120 in Northeast. Approval ad-limit_325 allows $120 so budget binds and backup ad-limit_327 $60 cannot be funded. It costs $5.85 per unique confirmed download vs $8.78 for ad_47.

**Booking check** Budget USD 120, held 0.00. ad_46 / scope_902 gets 120 (ad-limit_325 cap 120).

- **Evidence** The rationale incorrectly states that ad-limit_327 ($60) cannot be funded; the request budget is $120, but the campaign total is $800, allowing for additional spend if limits permit.
- **Reasoning** The reasoning fails to address the total campaign budget of $800, incorrectly implying that the $120 request budget is the only available funding for the entire campaign.
- **Decision** The decision to allocate $120 to ad_46 is correct based on the $120 limit in ad-limit_325, but the rationale incorrectly claims ad_47 cannot be funded due to budget constraints.

## case_414

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_92 $73 in California and ad_93 $70 in New York, hold $41. They keep paid, fulfilled orders past the return window. The early size cue test needs $60 but $41 leaves it $19 short so do not launch.

**Booking check** Budget USD 184, held 41.00. ad_92 / scope_321 gets 73 (scope cap 91) (ad-limit_61 cap 73). ad_93 / scope_322 gets 70 (scope cap 70).

- **Evidence** The answer incorrectly states the spend limit for scope_321 as 92 USD in the metrics, while ad-limit_61 explicitly caps it at 73 USD.
- **Reasoning** The answer fails to reconcile the requested budget of 184 USD with the proposed allocations and the actual spending limits defined in the provided records.
- **Decision** The proposed allocations exceed the scope_321 limit of 73 USD (ad-limit_61) and the total budget of 184 USD, and the test is not feasible due to insufficient remaining budget.

## case_416

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_107 $80 and ad_108 $45. Hold $15, so $125 supports the merchant's first completed test-mode checkout. The $125 cap binds over $140 and recommend the video test for test mode timing after approval.

**Booking check** Budget USD 140, held 15.00. ad_107 / scope_1429 gets 80 (ad-limit_582 cap 80). ad_108 / scope_1430 gets 45 (ad-limit_583 cap 60).

- **Evidence** The rationale claims a $125 cap binds over $140, but the request specifies a $140 remaining budget and a $125 shared cap effective 2026-10-20, creating a contradiction in available funds.
- **Reasoning** The answer fails to reconcile the $140 remaining budget with the $125 shared cap, and the proposed allocation logic is inconsistent with the provided budget constraints.
- **Decision** The proposed allocation of $125 exceeds the current effective shared cap of $125 when including the $15 unallocated budget, and the rationale incorrectly suggests $125 supports the merchant's checkout.

## case_418

Final writer `muse-ember-1.1` · Judge `gemini-3.5-flash-lite` · cross-family (Gemini)

> Fund ad_72 $150 in Parbhani. It has 19 confirmed verified eligible in-store purchases, above the 8 required, at $3.78 per outcome. ad_71 has 10 outcomes at $7.18, but scopes differ, so this is not a controlled comparison.

**Booking check** Budget USD 150, held 0.00. ad_72 / scope_542 gets 150 (scope cap 150).

- **Evidence** The answer cites ad-limit_109 for ad_71 correctly, but fails to account for explicit limits and proposes an over-allocation.
- **Reasoning** The prompt asks to commit the last $150, but the allocation assigns the entire remaining budget to a single ad variant while ignoring limits.
- **Decision** Allocating $150 to ad_72 violates ad-limit rules since ad_71 has an enforced cap of $75 and total budget remaining cannot support $150 allocation to a single line without checking other limits.

## case_422

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_01 $120. It has 20 confirmed eligible kit requests, clearing the 9 needed, at $4.18 each with 9.52% rejections. ad_05 also qualifies with 11 requests but costs $7.59 each so stays unfunded.

**Booking check** Budget USD 120, held 0.00. ad_01 / scope_547 gets 120.

- **Evidence** The rationale correctly identifies the outcome counts from reports 2393 and 2391, but fails to acknowledge that ad_05 exceeded its $60.00 limit (ad-limit_111).
- **Reasoning** The answer fails to address the budget limit violation for ad_05 and does not provide a plan for the remaining budget as requested by the client.
- **Decision** The decision to fund ad_01 is correct based on performance, but the allocation ignores the $60.00 spend limit for ad_05, which was already exceeded by the $83.53 delivery.

## case_425

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_97 $130. It costs $5.66 per fulfilled first app order versus $7.93 for ad_98. delivery_2248 is no benchmark as a partial scope_1286 extract with no fulfilled order count, only 216 engaged and 8388 page sessions.

**Booking check** Budget USD 130, held 0.00. ad_97 / scope_1287 gets 130 (scope cap 130).

- **Evidence** The records show delivery_2245 and delivery_2246 have already spent $951.36 each, exceeding the total campaign budget of $740.
- **Reasoning** The answer fails to address the budget overrun and incorrectly proposes spending $130 when the campaign budget is already exhausted.
- **Decision** The allocation of $130 exceeds the total campaign budget of $740, which has already been fully spent ($951.36 per ad) in the provided delivery records.

## case_426

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_21 $58 and ad_23 $77. $46 stays held for the overlay test. No result by the 2026-12-13 review since London clearance from 2026-12-11 gives a 2026-12-14 result though $23 per arm fits $46.

**Booking check** Budget USD 181, held 46.00. ad_21 / scope_297 gets 58 (scope cap 76) (ad-limit_25 cap 58). ad_23 / scope_298 gets 77 (scope cap 77).

- **Evidence** The answer incorrectly states the budget for ad_21 is $58, while the limit record ad-limit_25 confirms $58 is the max spend, but the delivery_765 shows $112 already spent.
- **Reasoning** The reasoning correctly identifies the timeline conflict but fails to account for the existing spend on ad_21, which already exceeds the $58 limit cited in the record.
- **Decision** The proposal fails the deadline requirement. The test start date of 2026-12-11 plus 1 day delivery and 2 days reporting results in a 2026-12-14 completion, missing the 2026-12-13 deadline.

## case_432

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_23 $67 with $68 held. ad_21 confirmed gift claims are pending until 2026-12-12 so no follow-up test can be decided yet. ad_23 has 50 confirmed gift claims at $8.13 each while display counts do not count.

**Booking check** Budget USD 135, held 68.00. ad_23 / scope_552 gets 67 (ad-limit_112 cap 67).

- **Evidence** The answer claims an unallocated budget of 68 USD, but the total campaign budget is 640 USD and total spend across deliveries 1154, 1155, and 1156 is 920.15 USD.
- **Reasoning** The answer fails to address the campaign's total budget exhaustion and incorrectly calculates the remaining funds available for allocation.
- **Decision** The allocation of 67 USD to ad_23 exceeds the remaining campaign budget of 135 USD minus the 342.35 USD and 406.6 USD already spent, which is negative.

## case_433

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_24 $110 in scope_253 with $30 held as it costs $5.29 on 17 downloads with 5.56% failed within 8% limit. Standard results 2026-02-26. Accelerated results 2026-02-25 and is feasible.

**Booking check** Budget USD 140, held 30.00. ad_24 / scope_253 gets 110 (scope cap 110) (ad-limit_698 cap 110).

- **Reasoning** The reasoning correctly identifies the feasibility of the Accelerated slot and the performance metrics, but fails to reconcile the total budget of $140 with the $110 allocation and $30 remainder.
- **Decision** The decision to allocate $110 is correct, but the proposal incorrectly includes $30 as held budget when the total budget is $140 and $110 is already allocated.

## case_441

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_47 $60 in scope_921 and $35 in scope_922. $25 stays held unallocated. It delivers 57 confirmed guide downloads at $3.62 versus 39 at $5.28 for ad_46, with each delivery meeting the failed guide delivery limit.

**Booking check** Budget USD 120, held 25.00. ad_47 / scope_921 gets 60 (scope cap 60) (ad-limit_345 cap 60). ad_47 / scope_922 gets 35 (scope cap 35).

- **Evidence** The evidence correctly identifies the performance metrics, but the allocation ignores the existing spend of $206.07 in scope_921, which already exceeds the $60 limit defined in scope_921.
- **Reasoning** The reasoning fails to account for the fact that the requested budget is for new allocations, yet the proposed amounts exceed the remaining capacity of the defined scopes.
- **Decision** The proposed allocation of $60 to ad_47 in scope_921 exceeds the $60 limit, but the limit is already fully consumed by prior spend. The allocation violates the scope's max_spend_usd.

## case_443

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_63 $140 for eligible first app opens. Approval ad-limit_347 allows $140 while budget binds the spend. Backup ad-limit_349 allows $70 for ad_64 but no budget remains to use it.

**Booking check** Budget USD 140, held 0.00. ad_63 / scope_923 gets 140 (scope cap 140) (ad-limit_347 cap 140).

- **Evidence** The delivery records (delivery_1725, delivery_1726) show spend of $986.15 each, which contradicts the campaign budget of $600.
- **Reasoning** The answer fails to address the budget exhaustion and incorrectly suggests funding ad_63 when the campaign budget is already exceeded.
- **Decision** The total campaign budget is $600, but the provided delivery records show $986.15 has already been spent on each ad, exceeding the total budget. No additional spend is available.

## case_444

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_85 $60 in Hyderabad and ad_86 $35 in Pune. Hold $25 as scope caps are reached. Delivery shows ad_85 at $3.83 with 147 orders beats $5.36, and ad_86 at $7.12 with 84 supports Pune.

**Booking check** Budget USD 120, held 25.00. ad_85 / scope_925 gets 60 (scope cap 60) (ad-limit_351 cap 60). ad_86 / scope_926 gets 35 (scope cap 35).

- **Evidence** The evidence correctly identifies the performance metrics from the delivery and outcome reports, but the allocation logic ignores the hard caps defined in scope_925 and scope_926.
- **Reasoning** The reasoning fails to account for the fact that the requested budget of $120 exceeds the combined remaining capacity of the approved scopes, which are already capped at $60 and $35 respectively.
- **Decision** The decision to fund ad_85 and ad_86 is correct based on performance, but the allocation exceeds the approved max_spend_usd limits defined in the scope records.

## case_446

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_102 $51 in Los Angeles and ad_101 $71 in Orange County. Hold $54 for a Los Angeles crop test. Test larger crop on same ad and switch only if fulfilled tiramisu orders rise within cancellation limit, budget fits with no review date given.

**Booking check** Budget USD 176, held 54.00. ad_102 / scope_323 gets 51 (scope cap 86) (ad-limit_64 cap 51). ad_101 / scope_324 gets 71 (scope cap 71).

- **Evidence** The answer claims a $51 allocation for ad_102 in scope_323, which matches the limit in ad-limit_64, but the total requested budget is $176, while the answer allocates $178.
- **Reasoning** The answer fails to reconcile the total budget of $176 with the proposed allocations of $51, $71, and $54, which sum to $176, but the answer incorrectly states the total budget as $176 while allocating $178.
- **Decision** The proposed allocation of $51 for ad_102 in scope_323 exceeds the $51 limit, but the total spend across the campaign exceeds the $176 budget provided in the request.

## case_452

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_72 $150 in scope_1297. Keep Parbhani participating parlour wording and centred storefront visible exactly as shipped. ad_71 shows Sambhajinagar not Parbhani so it fails, and no evidence shows name-first reduces errors.

**Booking check** Budget USD 150, held 0.00. ad_72 / scope_1297 gets 150 (scope cap 150).

- **Evidence** The answer claims ad_71 fails due to location, which is supported by asset1.inspection1, but the spend data for ad_72 in delivery_2260 already exceeds the scope_1297 limit.
- **Reasoning** The answer fails to address the user's specific question regarding whether showing the parlour name first would reduce location errors.
- **Decision** The decision to fund ad_72 is correct, but the allocation of $150 exceeds the scope_1297 max_spend_usd of $150 when combined with the existing $488.52 spend.

## case_459

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_24 $110, hold $30 today. Standard costs $28 and results 2026-02-26, so it misses the deadline. Accelerated costs $22 and results 2026-02-25, but 13 falls short of 16 needed.

**Booking check** Budget USD 140, held 30.00. ad_24 / scope_1306 gets 110 (scope cap 110) (ad-limit_701 cap 110).

- **Decision** The proposed test cannot be run because neither slot meets the requirements: the Standard slot misses the deadline, and the Accelerated slot lacks sufficient inventory (13 available vs 16 required).

## case_463

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_92 $62 and ad_93 $35. Hold $28 unspent. ad_92 costs $3.31 per kept Air Monarch IV order versus $4.73 for ad_93, and the 200 planning credits are not paid kept orders while $6.4 supports the other market.

**Booking check** Budget USD 125, held 28.00. ad_92 / scope_940 gets 62 (scope cap 62) (ad-limit_358 cap 62). ad_93 / scope_941 gets 35 (scope cap 35).

- **Evidence** The rationale references a 200 planning credit count that is not supported by the provided outcome reports for the specific ad variants.
- **Reasoning** The answer fails to reconcile the requested budget of 125 USD with the proposed allocations and does not clearly justify the selection based on the provided performance metrics.
- **Decision** The decision to fund ad_92 and ad_93 exceeds the total requested budget of 125 USD, and the rationale incorrectly calculates the unallocated budget based on the provided allocations.

## case_468

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_123 $155 in New York. It keeps $9821.9 after 4.76% returns within the 8% limit. Approval ad-limit_365 covers $155 and budget binds so backup ad-limit_367 $77 cannot be used.

**Booking check** Budget USD 155, held 0.00. ad_123 / scope_947 gets 155 (scope cap 155) (ad-limit_365 cap 155).

- **Evidence** The campaign total budget is $690, yet delivery_1764 and delivery_1765 show $804.10 spend each, which contradicts the provided budget constraints.
- **Reasoning** The answer fails to address the budget exhaustion and incorrectly assumes additional spend is available when the total campaign budget has already been exceeded.
- **Decision** The requested budget is $155, but the campaign total budget is $690 and the user has already spent $804.10 on each ad, exceeding the total budget.

## case_472

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_51 $62 and $35 in both approved markets with $28 held. It leads net contribution from retained eligible playsets customers keep through the return window. ad_50 trails despite the deck credit.

**Booking check** Budget USD 125, held 28.00. ad_51 / scope_949 gets 62 (scope cap 62) (ad-limit_369 cap 62). ad_51 / scope_950 gets 35 (scope cap 35).

- **Evidence** The answer claims $28 is unallocated, but the provided delivery records (delivery_1766, 1767, 1768) show total spend of $1,695.36, which exceeds the campaign's total budget of $440.
- **Reasoning** The answer fails to account for the fact that the campaign budget is already exhausted based on the provided delivery records, making the proposed funding plan infeasible.
- **Decision** The proposed allocation of $97 exceeds the total campaign budget of $440, as the provided spend records already total $1,695.36, leaving no remaining budget for new allocations.

## case_482

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_101 $67 in scope_574, hold $68. ad_102 settled at zero fulfilled paid featured tiramisu drink orders so cost is undefined. Cancellation stays within limit but does not offset zero, so propose control versus challenger test for ad_102.

**Booking check** Budget USD 135, held 68.00. ad_101 / scope_574 gets 67 (scope cap 135) (ad-limit_113 cap 67).

- **Decision** The decision to propose a test for ad_102 is correct given the zero outcome count, but the allocation of $67 exceeds the remaining budget of $135 minus previous spend.

## case_483

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_67 $145. It costs $5.55 per fulfilled featured multipack order versus $7.14 for ad_68. delivery_2282 is not a usable benchmark because it reports 2400 outbound clicks from scope_1311, not fulfilled orders.

**Booking check** Budget USD 145, held 0.00. ad_67 / scope_1312 gets 145 (scope cap 145).

- **Evidence** The rationale correctly identifies delivery_2282 as an unusable benchmark due to different metrics, but the provided spend data in delivery_2279 and delivery_2280 contradicts the campaign budget.
- **Reasoning** The answer fails to address the budget violation, as the campaign total is $720 and the provided delivery records show $999.80 spent per ad, totaling $1,999.60.
- **Decision** The allocation of $145 exceeds the total campaign budget of $720, but more critically, the spend is already over-budget as the provided delivery records show $999.80 spent per ad.

## case_488

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_75 $155 in Greater London. Approval ad-limit_383 allows $155 for attended Kangoo E-Tech test drives, so budget binds. Backup ad-limit_385 allows $77 in West Midlands but stays unused with no budget left.

**Booking check** Budget USD 155, held 0.00. ad_75 / scope_961 gets 155 (scope cap 155) (ad-limit_383 cap 155).

- **Evidence** The answer claims the total budget is exhausted, but the campaign budget is $810 and total spend is $567.84, leaving $242.16 available.
- **Reasoning** The reasoning incorrectly assumes the total campaign budget is exhausted, failing to account for the remaining $242.16 of the $810 total budget.
- **Decision** The decision to allocate $155 to ad_75 is correct based on the approval limit in ad-limit_383, but the answer incorrectly states the total budget is exhausted.

## case_505

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_117 $75 in California and ad_118 $35 in Florida. Hold $40 with both markets at max spend. ad_117 costs $3.62 per kept order with 162 orders versus $5.44 for ad_118 in California.

**Booking check** Budget USD 150, held 40.00. ad_117 / scope_975 gets 75 (scope cap 75) (ad-limit_397 cap 75). ad_118 / scope_976 gets 35 (scope cap 35).

- **Reasoning** The reasoning incorrectly suggests funding $75 and $35 while holding $40, but the total budget requested is $150; the plan ignores that the available capacity in the approved scopes is already exhausted.
- **Decision** The proposed allocation exceeds the max_spend_usd limits defined in scope_975 ($75) and scope_976 ($35) by attempting to allocate the full $150 budget despite these constraints.

## case_512

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_11 $62 in scope_980 and $35 in scope_981 with $28 held. It delivered 238 net fulfilled featured Apple units in scope_980 versus 154 for ad_09. The 112 units in scope_981 also meet the late gift fulfillment rate limit.

**Booking check** Budget USD 125, held 28.00. ad_11 / scope_980 gets 62 (scope cap 62) (ad-limit_399 cap 62). ad_11 / scope_981 gets 35 (scope cap 35).

- **Evidence** The answer incorrectly claims 28 USD is unallocated; the provided delivery records show significant prior spend (e.g., delivery_1810 at 1310.68 USD), contradicting the available budget context.
- **Reasoning** The answer fails to account for existing spend in the delivery records and incorrectly calculates the remaining budget, leading to an invalid funding proposal.
- **Decision** The proposed allocation exceeds the total campaign budget of 125 USD by suggesting 97 USD in spend while ignoring that the delivery records show over 1300 USD already spent per ad.

## case_514

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_93 $62 in New York for retained eligible Air Monarch IV orders. $63 stays held with no further usable spend. Local caps bind, with ad-limit_401 approval at $0 blocking ad_92 while ad-limit_403 backup allows $62 for ad_93.

**Booking check** Budget USD 125, held 63.00. ad_93 / scope_983 gets 62 (scope cap 80) (ad-limit_403 cap 62).

- **Evidence** The rationale claims $63 remains unallocated, but the request budget is $125 and the delivery records show $811.25 already spent, making the unallocated budget calculation mathematically impossible.
- **Reasoning** The answer fails to reconcile the requested $125 budget with the existing $811.25 spend per ad, leading to an incorrect and unsupported unallocated budget figure.
- **Decision** The allocation of $62 to ad_93 is correct based on the $62 limit in ad-limit_403. However, the total budget of $125 is exceeded by the proposed $62 allocation plus existing spend.

## case_518

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_127 $160 in scope_594. It projects $70.95 net from 31 qualifying orders on retained baskets. Both pass the 10% ceiling at 7.69% and 7.46% but ad_128 nets only $50.6 from 39 orders.

**Booking check** Budget USD 160, held 0.00. ad_127 / scope_594 gets 160 (scope cap 160) (ad-limit_764 cap 160).

- **Evidence** The rationale incorrectly states ad_128 nets only $50.60; the calculation for ad_128 (154 outcomes * $5.40 contribution) results in a higher net value than ad_127.
- **Reasoning** The answer failed to correctly calculate and compare the net value for both ads as requested, leading to an incorrect allocation decision.
- **Decision** The decision to allocate $160 to ad_127 is incorrect because ad_128 yields a higher net value ($879.40 vs $865.90) based on the requested calculation.

## case_526

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_97 $65 in Colorado and ad_98 $35 in Texas. $30 stays held under scope caps. Fulfilled first orders support ad_97 at $5.87 and ad_98 in Texas at $17.46, while the deck 154 for ad_98 is not a qualifying order.

**Booking check** Budget USD 130, held 30.00. ad_97 / scope_990 gets 65 (scope cap 65) (ad-limit_407 cap 65). ad_98 / scope_991 gets 35 (scope cap 35).

- **Evidence** The rationale incorrectly references a 'deck 154' for ad_98; the outcome report 3831 attributes 154 outcomes to ad_98, but the delivery reports show ad_98 had 88 and 55 outcomes respectively.
- **Reasoning** The answer fails to reconcile the total budget of $130 with the proposed $100 allocation, and the rationale contains contradictory statements regarding the attribution of outcomes.
- **Decision** The allocation exceeds the total budget of $130 by proposing $100, but the rationale incorrectly claims $30 is held under caps when the total budget is fully exhausted by the request.

## case_529

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_93 $62 in California and $35 in New York. Hold $28 back unallocated. It wins retained Air Monarch IV orders at $3.18 per order with 200 orders versus $4.55 with 140 for ad_92.

**Booking check** Budget USD 125, held 28.00. ad_93 / scope_994 gets 62 (scope cap 62) (ad-limit_413 cap 62). ad_93 / scope_995 gets 35 (scope cap 35).

- **Decision** The proposed allocation of $97 exceeds the requested budget of $125, but the rationale incorrectly claims $28 is unallocated when the total is $97. The allocation is valid within scope limits.

## case_534

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_131 $120. It costs $7.54 per verified first sandbox campaign published versus $9.7 for ad_132. delivery_2308 is not a usable benchmark because it reports landing sessions for scope_1330, not verified publishes.

**Booking check** Budget USD 120, held 0.00. ad_131 / scope_1331 gets 120 (scope cap 120).

- **Reasoning** The reasoning correctly compares ad_131 and ad_132 performance, but it ignores the total budget constraint and incorrectly implies the entire budget is exhausted.
- **Decision** The allocation of $120 to ad_131 is correct based on the primary metric cost per outcome, but the total campaign budget is $510, not $120.

## case_537

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_55 $65 in scope_996 and $35 in scope_997, holding $30. In scope_996 ad_55 had 65 demos at $7.39 versus 35 at $13.72 for ad_54. The deck credits ad_54 with 65, so delivery results overrule it.

**Booking check** Budget USD 130, held 30.00. ad_55 / scope_996 gets 65 (scope cap 65) (ad-limit_415 cap 65). ad_55 / scope_997 gets 35 (scope cap 35).

- **Reasoning** The reasoning correctly identifies ad_55 as the superior performer based on cost per outcome and secondary metrics, but fails to align the allocation with the specific scope-level spend caps.
- **Decision** The allocation exceeds the maximum spend limits defined in the scope records (scope_996: $65, scope_997: $35). The proposed $100 total is valid, but the individual allocations must respect scope caps.

## case_544

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_117 $150 for retained Soundgear Clips orders. Approval ad-limit_419 allows $150 in California, so the full budget is usable. No budget remains for backup ad-limit_421, so budget binds.

**Booking check** Budget USD 150, held 0.00. ad_117 / scope_1006 gets 150 (ad-limit_419 cap 150).

- **Evidence** The answer incorrectly states that $150 is available for ad_117, ignoring that the total campaign budget of $570 is already exhausted by the existing $689.50 spend.
- **Reasoning** The answer fails to account for the total campaign budget constraint, incorrectly proposing additional spend when the budget is already overspent.
- **Decision** The answer incorrectly claims $150 is available for additional spend, but the delivery records show $689.50 has already been spent, exceeding the total campaign budget of $570.

## case_545

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_98 $65 in scope_608, hold $65 uncommitted. It has 11 confirmed orders meeting the 9 needed at $10.79 and 7.95% uninstalls. ad_97 has none confirmed with its order on 2026-10-19 after the 2026-10-18 deadline.

**Booking check** Budget USD 130, held 65.00. ad_98 / scope_608 gets 65 (scope cap 130) (ad-limit_119 cap 65).

- **Evidence** The rationale claims ad_98 has 11 confirmed orders meeting the 9 needed, but the limit ad-limit_119 restricts spend to $65, which is already fully spent per delivery_1241.
- **Reasoning** The answer fails to address the full $130 budget request, proposing to hold $65 instead of allocating it, and ignores the specific spending cap constraint for ad_98.
- **Decision** The allocation of $65 to ad_98 exceeds the $65 limit defined in ad-limit_119, and the request asks to commit $130 total, which is not supported by the remaining capacity.

## case_546

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_29 $72 in Dallas–Fort Worth and $35 in Houston. Hold $38 unallocated. It drove 88 households at $4.12 versus 64 at $5.67 for ad_28, while the deck credit does not match ad_28.

**Booking check** Budget USD 145, held 38.00. ad_29 / scope_1008 gets 72 (scope cap 72) (ad-limit_423 cap 72). ad_29 / scope_1009 gets 35 (scope cap 35).

- **Reasoning** The answer fails to reconcile the $145 budget limit with the proposed $107 allocation, and the rationale mentions an unallocated amount that does not align with the provided budget.
- **Decision** The allocation of $107 exceeds the total requested budget of $145 minus the $38 unallocated, but the request asks to fund based on available room; however, the total spend exceeds the $145 limit.

## case_548

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_113 $145. Starter counts every starter while final counts one verified first published project per builder after URL and workflow check. ad_113 turns 480 starters into 180 verified versus 1000 into 120 for ad_114.

**Booking check** Budget USD 145, held 0.00. ad_113 / scope_609 gets 145.

- **Evidence** The rationale claims the budget is available for allocation, but delivery_1242 and delivery_1243 show spend of 638.80, which exceeds the 600 total campaign budget.
- **Reasoning** The answer fails to address that the campaign is already over-budget and provides an allocation for a budget that does not exist.
- **Decision** The total campaign budget is USD 600, but the provided delivery records show both ads have already spent USD 638.80 each, exceeding the total budget.

## case_552

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_63 $70 and ad_64 $35 in approved markets. Hold $35 as scope caps are reached. ad_63 leads with 210 eligible first app opens at $5.33 against 126 at $8.88, while the deck's 210 for ad_64 does not count.

**Booking check** Budget USD 140, held 35.00. ad_63 / scope_1013 gets 70 (scope cap 70) (ad-limit_424 cap 70). ad_64 / scope_1014 gets 35 (scope cap 35).

- **Evidence** The answer claims ad_64 has 210 outcomes based on a planning deck, but delivery_1859 and delivery_1860 show only 126 and 84 outcomes respectively, totaling 210 across two different scopes.
- **Reasoning** The reasoning fails to address the existing spend in the delivery records and incorrectly treats the planning deck's attribution as a substitute for actual delivery performance.
- **Decision** The allocation exceeds the total budget of $140 requested in the prompt, as the answer proposes $105 in funding but ignores the $1118.74 and $1188.60 already spent in delivery records.

## case_555

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_64 $70 in scope_619. $70 is held. ad_64 has 12 confirmed eligible attributed first app opens meeting the 10 minimum at $9.24 while ad_63 is pending until 2026-09-18 past the 2026-09-17 deadline.

**Booking check** Budget USD 140, held 70.00. ad_64 / scope_619 gets 70 (scope cap 140) (ad-limit_120 cap 70).

- **Evidence** The rationale incorrectly claims $70 is held; however, ad-limit_120 restricts ad_64 to $70 total, and delivery_1258 shows $110.92 has already been spent.
- **Reasoning** The answer fails to address the total $140 budget request, instead proposing an allocation that violates the existing spend limit for the selected ad.
- **Decision** The allocation of $70 to ad_64 exceeds the remaining budget capacity of $0, as the ad has already spent $110.92 against a $70 limit defined in ad-limit_120.

## case_559

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_51 $62. $63 is held unallocated. ad_51 has 13 kept playset orders over 11 worth $222.94 with 5.68% late delivery inside 8% while ad_50 stays unproven pending 2026-12-20 past 2026-12-19.

**Booking check** Budget USD 125, held 63.00. ad_51 / scope_622 gets 62 (scope cap 125) (ad-limit_121 cap 62).

- **Reasoning** The answer fails to address the request to commit the full $125, instead proposing to hold $63, which does not fulfill the user's request for a plan to commit the remaining budget.
- **Decision** The allocation of $62 to ad_51 is valid, but the remaining $63 cannot be committed as the request asks to commit $125 total, exceeding the $62 limit for ad_51.

## case_567

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_37 $155 in California for first completed trade-in estimates. ad-limit_443 allows $155 so budget binds and no additional spend remains. ad-limit_445 allows $77 for ad_38 in New York but no funds remain for backup.

**Booking check** Budget USD 155, held 0.00. ad_37 / scope_1025 gets 155 (ad-limit_443 cap 155).

- **Evidence** The rationale claims no additional spend remains, which contradicts the provided total campaign budget of $780 and the requested allocation of only $155.
- **Reasoning** The answer fails to address the full available budget of $780, incorrectly stating that no funds remain after a single $155 allocation.
- **Decision** The total campaign budget is $780, but the answer incorrectly claims no funds remain after allocating $155, ignoring the remaining $625 of the total budget.

## case_568

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_09 $125 in scope_627. It has 21 confirmed net fulfilled featured Apple units, above the required 10. It meets the late gift fulfillment rate limit at 2.96% while ad_11 has 12 outcomes at 3.54% but is not funded today.

**Booking check** Budget USD 125, held 0.00. ad_09 / scope_627 gets 125 (scope cap 125).

- **Reasoning** The reasoning fails to address the specific budget constraint for ad_11, which has a hard limit of $62.00 per ad-limit_122, and ignores the total campaign budget limit.
- **Decision** The allocation of $125 to ad_09 exceeds the remaining budget capacity for the scope, as the total budget is $650 and the request implies exhausting the final $125.

## case_571

Final writer `muse-spark-1.3-contributor` · Judge `gemini-3.1-flash-lite` · cross-family (Gemini)

> Fund ad_23 $67 with $68 held. ad_21 settled at zero confirmed gift claims so no cost per claim can be committed now, superseding the pending notice. The rejected rate meets its limit separately and the follow-up test gets no rollout money.

**Booking check** Budget USD 135, held 68.00. ad_23 / scope_628 gets 67 (ad-limit_123 cap 67).

- **Evidence** The answer incorrectly states the total budget is USD 640 while the request specifies a budget of USD 135 for this case, and the spend calculations are inconsistent with the provided records.
- **Reasoning** The reasoning fails to address the specific budget constraints provided in the request and incorrectly calculates the remaining budget, leading to an invalid funding proposal.
- **Decision** The total campaign budget is USD 640, but the answer incorrectly claims USD 68 is held and suggests funding ad_23 with USD 67, exceeding the remaining budget capacity.
