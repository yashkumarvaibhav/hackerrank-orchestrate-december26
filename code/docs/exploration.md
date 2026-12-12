# Campaign evidence and booking decisions

Read against the [problem statement](../../problem_statement.md), [JSON guide](../../dataset/output_json.md), [scored requests](../../dataset/marketing_requests.csv), [sample requests](../../dataset/sample_marketing_requests.csv) and [worked answers](../../dataset/sample_output.csv). Counts below describe this checkout. Dates in the traces are in 2026 and amounts are USD.

**The main risk is selecting the wrong evidence before doing the arithmetic.** A later snapshot can count a different population, a peer can have no case ID, and the operative price can be buried in a placement note. The four worked answers reproduce numerically, but one leaves a requested calculation unanswered. The 37 examples span every client yet contain just two completed experiments versus 96 in the scored set.

## 1. Inventory and joins

Each SQLite file contains the table of the same name. Unless split out, counts include both request sets and independent peer records. Counts of cases below use distinct IDs.

| Source | Rows | Grain and join |
|---|---:|---|
| marketing_requests.csv | 500 | One scored case, 329 distinct question strings. Use actual IDs, which reach case_643 and have gaps. |
| sample_marketing_requests.csv | 37 | Same 13 fields, case_01–35 plus case_636 and case_637. No overlap with scored IDs. |
| sample_output.csv | 37 | One worked answer per sample case. Five JSON arrays plus case ID, unallocated dollars and rationale. |
| output.csv in dataset | 0 | Eight-column header only. A future scored run writes a separate root file. |
| campaign_briefs/ | 30 files | Match the embedded campaign ID, not the brand filename. Read audience, event, exclusions, budget, testing allowance and timing alongside each request. Both sets span all 30. |
| case_scopes | 1,239 | Unique scope_id. 1,066 scored + 128 sample + 45 peer. Request → 1–4 scopes via case_id. Check country, region, audience, age, device, OS, language, platform and channel. |
| delivery_report | 2,155 | Unique delivery_id. 1,584 scored + 526 sample + 45 peer. Join scope_id, then ad_id. Date, impressions, clicks, interactions, starts and spend belong to this grain. |
| ads | 221 | Unique ad_id. 207 campaign, 14 peer across 10 client campaigns. Campaign ID gives context, ad_source and brand identify ownership. All ads have delivery history. |
| outcome_reports | 4,571 | Unique report_id → delivery_id. 2,289 funnel rows on 2,155 deliveries and 2,282 outcome rows on 2,113. 90 rows belong to peers. |
| secondary_reports | 2,193 | Unique report_id → delivery_id. 2,096 deliveries, including 28 peers. Metric, numerator, denominator, review window and publication/settlement dates. |
| ab_tests | 210 | 210 distinct delivery assignments across 98 comparisons. Join delivery_id back to scope and case. Group by (comparison_id, arm_id). The same two arm labels recur. |
| ad_limits | 792 | Unique limit_id. Join on **both** scope_id and ad_id. 424 pairs, 194 with revisions. 782 rows across 248 scored cases, 10 across 7 samples. |
| video_segment_metrics | 594 | Unique segment_report_id → delivery_id. 146 rows on 48 scored deliveries, 448 on 222 sample deliveries. Original-video millisecond bounds, playback counts, CTA clicks, publication date. |
| media/ | 88 files | 60 JPEGs and 28 MP4s. All referenced paths resolve, all files referenced. Images and videos decoded for inventory, with a frame check of the cited Starbucks interval below. |

### Where joins change the decision

- **Separate inventory from history.** Of 658 eligible scored scopes, 558 have positive dollar caps, 20 have zero and 80 have no numeric cap. Samples have 59 positive and 9 zero. A blank supplies no numeric ceiling by itself. Check other limits. The 408 scored and 60 sample ineligible scopes can explain history. A left join preserves scope_210 (case_161), scope_243 (case_58) and scope_1457 (case_639), which have no deliveries. Ten scope/ad pairs each have two deliveries. Never infer an ID from row order.
- **Recover detached benchmarks.** The 45 peer scopes have null case_id, eligibility and cap. All 45 peer deliveries disappear in an inner join to requests. Resolve a named delivery directly, or look up peer ads by client campaign and brand, then follow delivery → scope and reports. Apply the requesting cutoff and verify event, audience, offer, dates and measurement definition. Peer creative can inspire a test without establishing a fair performance target. Never fund it.
- **Avoid multiplication.** Select report versions independently before joining to spend. For outcome rows, 165 (delivery, event, stage) groups have two records and two have three. For secondary rows, 75 (delivery, metric) groups have two and one has three. Check definitions and windows before taking the latest applicable revision. In case_164, delivery_923 has 23 signed outcomes (outcome-report_1879) at the January 29 cutoff. The newer dashboard count of 27 (outcome-report_5212) includes repeated submissions and pending checks. The signed revision to 13 (outcome-report_1882) arrives January 30, too late. A rolling dashboard cannot substitute for the signed seven-day cohort. Read the extra metrics too. Ten scored cases have secondary rows for a different metric, including case_382 with a separate live-mode check.
- **Use as_of inclusively.** All case-linked delivery dates and comparison/segment publication dates pass that date check. Exclude 54 outcome and 71 secondary rows published later. The deadline governs action, not historical visibility. Across all reports there are 62 null outcome counts and 77 null secondary numerators with settlement dates. There are also 20 measured zero outcomes and 95 zero numerators. A blank with an expected report is pending. Missing usable evidence or an undefined ratio is unavailable. Label incomplete windows and projections separately. Of 2,110 client deliveries, 42 lack an outcome-stage row and 42 lack a secondary row. Never promote a funnel count to a sale.
- **Apply the correct unit.** Compare exact fractions before display rounding. Sum compatible counts and spends before division. Cost at zero outcomes is undefined. Use the request's operator, including floors, and its remaining budget. For example the Starbucks brief gives $580 total and a $280 testing allowance while case_01 has $180 left. Do not subtract historical delivery spend again.
- **Read the limit reason.** 116 limit rows are published after cutoff and 184 take effect after cutoff, overlapping sets. Check both dates and which booking the terms govern. Only 18 rows have remaining_capacity. A unit limit needs an explicit conversion rule to become dollars. Signed notes can also specify fees, creative requirements, enrollment, destinations or incentive terms. Shared caps can appear in the question itself.
- **Rebuild experiments.** 182 arms have one delivery and 14 have two. Inspect assignment_method, changed_element and held_fixed on every member. Identify assignment or cohort differences before pooling. A multivariate comparison supports a whole-ad finding. Segment engagement alone cannot prove a qualifying-outcome lift.
- **Split media_path on line breaks.** Eight ads have empty paths, 207 have one, three have three and three have eight. Preserve gallery order and resolve relative to dataset/. For example the DailyObjects fit-and-finish gallery has eight JPEGs. Reused media do not imply identical copy or CTA. Cache observations by file and original time range, then check each ad's own context.

## 2. Reconstructing four worked answers

The tables give the complete eligible metric sets. In each row the delivery supplies spend, the funnel column gives the earlier event, O supplies confirmed qualifying count and S supplies the review fraction. Dates next to O and S are publication dates. **Bold IDs** are literal evidence_refs_json entries. Other IDs make the arithmetic auditable even where the sample omitted a direct citation. Each case ID heading is itself a cited request. All eight eligible scopes are US Facebook feed, mobile, age 18+. All rates are percentages. A pending rate has null value and null meets_limit. The other rows show the confirmed pass/fail result.

### case_01 · Starbucks

campaign_03 · 2026-06-05 cutoff · 2026-06-07 deadline · $180 available. Primary `cost_per_outcome` on `first_fulfilled_attributed_app_order`. Secondary `seven_day_uninstall_rate` <= 10%.

#### Seattle · **scope_29** · iOS · $110 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_13 | delivery_03 · 05-27 · $90 | outcome-report_05 · 30 | **outcome-report_06** · 05-30 · 15 | $6 | **secondary-report_03** · 06-04 · 1/30 | 3.33% pass |
| ad_12 | **delivery_04** · 05-31 · $90 | outcome-report_07 · 28 | outcome-report_08 · 06-03 · 9 | $10 | **secondary-report_04** · 06-05 · ?/28 | pending to 06-08 |

#### Boston · scope_110 · iOS · $70 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_13 | delivery_01 · 05-26 · $72 | outcome-report_01 · 25 | **outcome-report_02** · 05-29 · 12 | $6 | **secondary-report_01** · 06-03 · 3/25 | 12% fail |
| ad_12 | delivery_02 · 05-26 · $72 | outcome-report_03 · 25 | **outcome-report_04** · 05-29 · 8 | $9 | **secondary-report_02** · 06-03 · 1/25 | 4% pass |

[Starbucks brief](../../dataset/campaign_briefs/starbucks.md) · New eligible iPhone customers, language unspecified. All four deliveries qualify for review. The funnel is attributed new installs, followed by one first fulfilled app order per new customer. The brief specifies install within 24 hours of click and first paid order within 48 hours of install. The reports give aggregates, so individual timestamps cannot be rechecked. Divide spend by orders and check uninstalls over seven days.

- **ab-test_01**, reported June 3, randomized Boston on May 26. arm_01 = delivery_01, ad_13 video, $72/12 = $6, 3/25 = 12% fails. arm_02 = delivery_02, ad_12 text, $72/8 = $9, 1/25 = 4% passes. Video saved $3 per order but added eight percentage points of uninstalls. Both ads carry the same “On a tight break?” caption and Install Now CTA. Copy, CTA, offer, audience, placement, dates and spend were held fixed. Only the attachment changed. The test does not isolate the phone shot.
- **ad-limit_01**, published and effective June 5, limits Boston text to $55 within $70. Its capacity is 12, with no tighter dollar rule stated. Seattle video costs $90/15 = $6 and passes at 1/30. Seattle text costs $90/9 = $10. The cited delivery_04 has 7,430 impressions and 151 clicks. Its June 5 notice expects June 8, a day beyond the June 7 deadline. Exclude secondary-report_05 even though it eventually reports 0/28.
- Book ad_12 Boston $55 and ad_13 Seattle $110, leaving $180 − $55 − $110 = **$15**. These placements fit either booking order.
- **video-segment_02**, delivery_03, reported May 28, covers 3,000–4,000 ms with 690 → 580 playbacks and 36 CTA clicks. Frames in [ad_13](../../dataset/media/starbucks/scheduled-pickup-1094349916323568.mp4) show a hand holding a phone and “Order ahead in the app” at 00:03–00:04. The video supplies the words, the segment supplies timing and counts. The proposed comparison has null ID. Compare current opening with that shot first, keeping Seattle audience, copy, CTA, offer and placement fixed. Switch only after both arms settle if cost per fulfilled first order falls and seven-day uninstalls stay ≤10%. No test price is supplied.

### case_03 · Target

campaign_02 · 2026-12-11 cutoff · 2026-12-13 deadline · $185 available. Primary `max_confirmed_outcomes` on `net_fulfilled_featured_apple_unit`. Secondary `late_gift_fulfillment_rate` <= 6%.

#### Chicago · **scope_76** · Android · $73 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_08 | **delivery_35** · 11-30 · $64 | outcome-report_69 · 38 | **outcome-report_70** · 12-05 · 19 | 19 | **secondary-report_39** · 12-08 · 4/23 | 17.39% fail |
| ad_06 | **delivery_36** · 11-29 · $64 | outcome-report_71 · 42 | **outcome-report_72** · 12-04 · 15 | 15 | **secondary-report_40** · 12-07 · 1/24 | 4.17% pass |
| ad_11 | delivery_37 · 11-30 · $64 | outcome-report_73 · 44 | **outcome-report_74** · 12-05 · 13 | 13 | **secondary-report_41** · 12-11 · ?/14 | pending to 12-12 |
| ad_09 | delivery_38 · 11-29 · $64 | outcome-report_75 · 53 | **outcome-report_76** · 12-04 · 9 | 9 | **secondary-report_43** · 12-07 · 1/10 | 10% fail |
| ad_07 | delivery_39 · 11-28 · $64 | outcome-report_77 · 52 | **outcome-report_78** · 12-03 · 5 | 5 | **secondary-report_44** · 12-06 · 1/6 | 16.67% fail |

#### Twin Cities · **scope_115** · iOS · $0 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_08 | delivery_25 · 11-28 · $64 | outcome-report_49 · 42 | **outcome-report_50** · 12-03 · 17 | 17 | **secondary-report_28** · 12-06 · 4/21 | 19.05% fail |
| ad_06 | delivery_26 · 11-28 · $64 | outcome-report_51 · 41 | **outcome-report_52** · 12-03 · 14 | 14 | **secondary-report_29** · 12-06 · 1/15 | 6.67% fail |
| ad_11 | delivery_27 · 11-29 · $64 | outcome-report_53 · 41 | **outcome-report_54** · 12-04 · 11 | 11 | **secondary-report_30** · 12-11 · ?/12 | pending to 12-12 |
| ad_09 | delivery_28 · 11-28 · $64 | outcome-report_55 · 44 | **outcome-report_56** · 12-03 · 8 | 8 | **secondary-report_32** · 12-06 · 1/9 | 11.11% fail |
| ad_07 | delivery_29 · 11-28 · $64 | outcome-report_57 · 49 | **outcome-report_58** · 12-03 · 6 | 6 | **secondary-report_33** · 12-06 · 1/7 | 14.29% fail |

[Target brief](../../dataset/campaign_briefs/target.md) · Eligible holiday gift shoppers, en-US. Exclude scope_50 and scope_111, ten deliveries in total. Count net fulfilled featured Apple units after cancellations and returns, not featured units ordered. Every spend is $64. The primary is the O count itself. S measures late orders over three days, with a separate denominator. Exclude December 12 revisions secondary-report_31 and secondary-report_42.

Twin Cities has zero room. Chicago delivery_35 (7,734 impressions, 152 clicks) leads with 19 units but 4/23 late. The **largest permissible count is 1** because floor(23 × 0.06) = 1. One gives 4.35%, two give 8.70%. This requested answer is missing from the sample rationale. Chicago delivery_36 is the sole pass. Book ad_06 up to $73, leaving $185 − $73 = **$112**. The zero Twin Cities cap supports no new spend. The sample's explanation that the buy ended goes beyond the numeric cap.

### case_12 · Barnes & Noble

campaign_11 · 2026-12-16 cutoff · 2026-12-18 deadline · $125 available. Primary `net_value` on `retained_eligible_playset_order`. Secondary `playset_return_rate` <= 13%.

#### Northeast · **scope_46** · iOS · $89 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_51 | delivery_185 · 12-03 · $58 | outcome-report_369 · 44 | **outcome-report_370** · 12-10 · 19 | $436 | **secondary-report_206** · 12-11 · 4/23 | 17.39% fail |
| ad_53 | **delivery_186** · 12-03 · $73 | outcome-report_371 · 33 | **outcome-report_372** · 12-10 · 16 | $343 | **secondary-report_207** · 12-11 · 1/17 | 5.88% pass |
| ad_52 | delivery_187 · 12-05 · $80 | outcome-report_373 · 40 | **outcome-report_374** · 12-12 · 12 | $232 | **secondary-report_208** · 12-16 · ?/13 | pending to 12-17 |
| ad_50 | delivery_188 · 12-03 · $58 | outcome-report_375 · 40 | **outcome-report_376** · 12-10 · 8 | $150 | **secondary-report_210** · 12-11 · 1/9 | 11.11% pass |

#### Midwest · **scope_101** · Android · $75 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_51 | delivery_193 · 12-05 · $76 | outcome-report_385 · 32 | **outcome-report_386** · 12-12 · 18 | $392 | **secondary-report_215** · 12-13 · 4/22 | 18.18% fail |
| ad_53 | **delivery_194** · 12-04 · $61 | outcome-report_387 · 44 | **outcome-report_388** · 12-11 · 15 | $329 | **secondary-report_216** · 12-12 · 1/16 | 6.25% pass |
| ad_52 | delivery_195 · 12-04 · $72 | outcome-report_389 · 32 | **outcome-report_390** · 12-11 · 13 | $266 | **secondary-report_217** · 12-16 · ?/14 | pending to 12-17 |
| ad_50 | delivery_196 · 12-04 · $76 | outcome-report_391 · 33 | **outcome-report_392** · 12-11 · 8 | $132 | **secondary-report_219** · 12-12 · 1/9 | 11.11% pass |

[Barnes & Noble brief](../../dataset/campaign_briefs/barnes-and-noble.md) · Eligible holiday playset shoppers, en-US. Exclude scope_41 and scope_102, eight deliveries. The funnel is orders placed. For each ad use retained eligible playset orders × $26 from the request minus observed spend. Review returns over three days. Exclude December 17 revisions secondary-report_209 and secondary-report_218.

Ad_51 has the highest absolute value in each market but fails both limits. Ad_52 awaits review. Ad_50 passes but earns $150/58 = $2.59 and $132/76 = $1.74 per dollar. Ad_53 earns (15 × $26 − $61)/$61 = $329/$61 = **$5.39** in the Midwest versus (16 × $26 − $73)/$73 = $343/$73 = **$4.70** in the Northeast. Reserve Midwest $75 first, then min($89, $125 − $75) = $50 Northeast, leaving **$0**. The two ratios describe observed efficiency. No future sales volume is asserted.

### case_25 · Lovable

campaign_24 · 2026-02-15 cutoff · 2026-02-18 deadline · $171 available. Primary `cost_per_outcome` on `verified_first_published_working_project`. Secondary `published_workflow_verification_rate` >= 94%.

#### Northeast · **scope_53** · iOS · $0 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_113 | delivery_405 · 02-04 · $64 | outcome-report_809 · 51 | **outcome-report_810** · 02-08 · 19 | $3.37 | **secondary-report_452** · 02-12 · 19/23 | 82.61% fail |
| ad_115 | delivery_406 · 02-04 · $60 | outcome-report_811 · 44 | **outcome-report_812** · 02-08 · 15 | $4 | **secondary-report_453** · 02-12 · 15/16 | 93.75% fail |
| ad_116 | delivery_407 · 02-02 · $54 | outcome-report_813 · 44 | **outcome-report_814** · 02-06 · 13 | $4.15 | **secondary-report_454** · 02-15 · ?/14 | pending to 02-16 |
| ad_114 | delivery_408 · 02-03 · $76 | outcome-report_815 · 47 | **outcome-report_816** · 02-07 · 10 | $7.6 | **secondary-report_456** · 02-11 · 10/11 | 90.91% fail |

#### West Coast · **scope_94** · Android · $65 cap

| Ad | Delivery · date · spend | Funnel · count | O · date · count | Primary | S · date · reviewed | Rate · limit |
|---|---|---|---|---:|---|---|
| ad_115 | delivery_413 · 02-02 · $70 | outcome-report_825 · 48 | **outcome-report_826** · 02-06 · 17 | $4.12 | **secondary-report_461** · 02-10 · 17/21 | 80.95% fail |
| ad_113 | **delivery_414** · 02-02 · $50 | outcome-report_827 · 49 | **outcome-report_828** · 02-06 · 15 | $3.33 | **secondary-report_462** · 02-10 · 47/50 | 94% pass |
| ad_114 | delivery_415 · 02-03 · $57 | outcome-report_829 · 35 | **outcome-report_830** · 02-07 · 13 | $4.38 | **secondary-report_463** · 02-15 · ?/14 | pending to 02-16 |
| ad_116 | delivery_416 · 02-03 · $53 | outcome-report_831 · 38 | **outcome-report_832** · 02-07 · 9 | $5.89 | **secondary-report_465** · 02-11 · 9/10 | 90% fail |

[Lovable brief](../../dataset/campaign_briefs/lovable.md) · Eligible first-time builders, en-US. Exclude scope_15 Gothenburg and scope_85 Melbourne, eight deliveries. The funnel counts starter projects. Divide spend by verified first published working projects. The separate three-day workflow review uses its own numerator and denominator. Exclude February 16 revisions secondary-report_455 and secondary-report_464.

Northeast has zero room and 15/16 = 93.75% still misses the floor. West Coast delivery_414 gives $50/15 = $3.33 and 47/50 = **94%**, an inclusive pass. The counterfactual removes one verified project while retaining 50 reviewed, so 46/50 = **92%**, a fail. Book ad_113 up to $65, leaving $171 − $65 = **$106**.

### Reconciliation result

**No unreproduced gold numbers** among these four. The 30 primary and secondary pairs, six bookings, four balances and 79 evidence entries reconcile with the underlying records. The tables mark the cited sources, including the pending notices. The three non-Starbucks rows have empty creative and comparison arrays and no assigned experiments. Placement ranking there is observational. The main omissions are the case_03 tolerance calculation and the absence of a direct outcome-report_08 citation for case_01's $10. The latter can still be recovered through delivery_04. The samples show feasible choices, not a universal optimization rule.

## 3. What the 500 requests ask

The structured objective gives one exhaustive split.

| Objective | Scored | Samples |
|---|---:|---:|
| cost_per_outcome | 418 | 34 |
| max_confirmed_outcomes | 30 | 1 |
| net_value | 52 | 2 |
| Total | 500 | 37 |

The table below is a separate, mutually exclusive reading of the main task. It uses recurring question openings and explicit instructions, then groups the individual account scenarios by the decision required. Numbers in the last column are case_id suffixes. Similar wording often hides different evidence. Keep every case separate even when its question text repeats.

| Main task | Cases | What distinguishes the group | Case IDs |
|---|---:|---|---|
| Delivery efficiency | 44 | Where would the next spend go, and which breakdown matters? | 49, 90, 94, 117, 169, 173, 175, 178, 183, 208, 211, 213, 214, 215, 234, 255, 270, 289, 295, 297, 316, 340, 342, 351, 362, 372, 387, 434, 447, 450, 460, 464, 484, 491, 519, 538, 543, 547, 593, 602, 603, 608, 611, 624 |
| Evidence minimum | 40 | Can we commit the last dollars given a minimum confirmed count? | 43, 70, 74, 81, 87, 102, 114, 118, 129, 139, 149, 177, 225, 227, 238, 253, 254, 298, 311, 315, 327, 348, 390, 418, 421, 422, 487, 498, 522, 535, 545, 555, 559, 568, 597, 609, 619, 621, 634, 635 |
| Historical benchmark | 38 | A past campaign report names a client reference delivery. Check comparability. | 46, 57, 73, 99, 133, 140, 142, 152, 198, 217, 240, 273, 274, 277, 285, 287, 288, 306, 314, 325, 336, 350, 354, 364, 413, 425, 448, 469, 483, 485, 502, 517, 534, 573, 582, 587, 606, 607 |
| Creative ranking | 36 | Which creative earns the next spend under the limit? | 38, 60, 111, 116, 141, 147, 151, 179, 180, 218, 226, 231, 243, 299, 309, 322, 360, 361, 395, 408, 417, 453, 461, 466, 481, 497, 507, 510, 521, 542, 551, 553, 562, 577, 580, 590 |
| Attribution by market | 34 | The latest deck credits one ad. Check local support. | 37, 150, 156, 201, 212, 256, 258, 261, 265, 266, 330, 334, 353, 396, 419, 430, 441, 444, 463, 472, 505, 512, 526, 529, 537, 546, 552, 556, 575, 584, 585, 591, 605, 620 |
| Operating capacity | 34 | Which additional spend can actually run before cutoff? | 62, 115, 148, 191, 290, 312, 335, 365, 367, 370, 385, 398, 400, 423, 436, 443, 462, 467, 468, 473, 480, 488, 492, 499, 514, 544, 557, 567, 574, 576, 589, 617, 622, 629 |
| Causal attribution | 30 | The account team credits one edit. Verify isolation. | 41, 47, 48, 77, 80, 112, 123, 134, 166, 184, 244, 250, 294, 317, 318, 337, 347, 378, 393, 411, 424, 427, 438, 486, 501, 503, 531, 539, 613, 632 |
| Zero versus pending | 20 | The client asks whether to revise after launch. Check settlement first. | 55, 83, 109, 119, 124, 168, 172, 210, 232, 235, 260, 263, 281, 366, 406, 432, 482, 525, 571, 578 |
| Placement review | 20 | Which existing ad meets the required cue? | 61, 64, 132, 157, 171, 242, 257, 267, 276, 304, 326, 407, 451, 452, 516, 572, 581, 595, 599, 610 |
| A/B transfer | 18 | Review the A/B report for use in the next flight. | 85, 89, 128, 196, 200, 222, 251, 302, 399, 415, 437, 458, 471, 474, 479, 528, 550, 561 |
| Two-market rollout | 16 | Split spend and assess an unapproved comparison. | 100, 195, 205, 224, 313, 319, 320, 328, 402, 404, 465, 533, 600, 618, 628, 631 |
| Funnel discrepancy | 12 | Explain why an upstream event and final result disagree. | 65, 67, 135, 155, 199, 202, 272, 329, 339, 548, 554, 604 |
| Named peer | 19 | Assess engagement and borrow a specific idea. | 68, 72, 106, 131, 160, 170, 176, 190, 193, 229, 283, 300, 331, 359, 371, 377, 384, 494, 601 |
| Shared cap | 18 | Apply dated combined limits and design a later test. | 82, 143, 165, 207, 221, 264, 332, 333, 375, 383, 386, 392, 401, 416, 495, 500, 515, 523 |
| Creative, completed test and redesign | 30 | Explicit timestamp, image or copy evidence plus both arms and one new test. | 71, 78, 86, 93, 126, 127, 192, 216, 228, 241, 246, 249, 268, 305, 376, 379, 388, 391, 394, 397, 409, 435, 454, 455, 456, 536, 579, 588, 612, 627 |
| Incentivized reservation | 10 | Use net projected contribution for mutually exclusive buys. | 59, 145, 245, 282, 291, 343, 346, 470, 518, 626 |
| Inline test quote | 14 | A separate slot has a media price per arm. | 91, 113, 121, 122, 153, 182, 233, 352, 374, 414, 446, 490, 592, 598 |
| Signed test quote | 6 | Recover prices, sample capacity and timing from limit notes. | 50, 88, 138, 426, 433, 459 |
| Signed product values | 6 | One more block, different contribution by ad. | 36, 44, 158, 296, 532, 569 |
| Fixed volume projection | 10 | One whole booking, round down projected outcomes. | 54, 63, 197, 247, 307, 308, 440, 477, 520, 586 |
| Portfolio forecast | 2 | Compare fixed combinations and overlapping inventory. | 293, 442 |
| Assignment and rollout audit | 14 | Reconstruct experimental cohorts and release conditions. | 52, 58, 107, 161, 219, 355, 412, 449, 457, 541, 565, 596, 638, 639 |
| Reporting audit | 12 | Resolve snapshot, denominator or additional quality checks. | 76, 164, 189, 209, 323, 349, 358, 380, 382, 389, 429, 431 |
| Asset and destination approval | 12 | Inspect actual art, copy, gallery, button or video against signed terms. | 75, 101, 103, 162, 188, 236, 237, 303, 513, 570, 614, 625 |
| New peer-inspired brief | 1 | Specify an original still, message and client booking. | 275 |
| Language attribution | 2 | Compare Telugu copy in the assigned audience. | 640, 641 |
| Bounded audit | 2 | Authorize Spanish only under worst-case routing. | 642, 643 |

### Coverage gaps that matter for design

These counts overlap. They measure explicit tasks or available evidence as indicated, rather than word hits. For example, “test mode” can describe Stripe's success event and “project” can be a Lovable noun.

| Skill or evidence | Scored | Samples | What the examples miss |
|---|---:|---:|---|
| Price a proposed experiment | 20 | 2 | Both samples use $25 per arm. Six scored prompts add a one-time fee directly and six others delegate the quote to signed notes. |
| Named peer creative | 20 | 1 | 19 engagement reviews and the Renault brief, versus case_33. The 38 other historical benchmark prompts point to client deliveries. |
| Explicit timestamp wording | 30 | 2 | Scored wording permits timestamp, image detail **or** copy. Twenty of those 30 have linked video segments. Samples 01 and 34 actually give timestamps. |
| Any linked segment data | 26 | 17 | Raw segment availability overstates the number requiring a video decision. Conversely 236 scored cases have an MP4 somewhere in client history, even without segment rows in many cases. |
| Explicit language tasks or bilingual arms | 6 | 0 | Four concern Telugu copy or translation. Two use English and Spanish with uncertain routing. |
| Nonblank incentive_cost_usd | 10 | 0 | Incentive is per projected outcome. Both net-value samples use straightforward historical contribution. |
| Explicit rollout projections | 22 | 0 | Ten fixed volume blocks, ten incentivized bookings and two fixed portfolios. Sensitivity to losing one historical outcome is a different calculation. |
| Recorded comparisons | 96 | 2 | Samples 01 and 32 have one delivery per arm. All 14 multi-delivery arms occur in scored cases. |
| Null primary outcome report present | 61 | 0 | Secondary pending notices, by contrast, appear in 31 samples and 12 scored cases. |
| Measured zero outcome present | 20 | 0 | A zero can trigger a redesign. A pending count cannot establish zero. |
| Secondary floor ≥ | 10 | 4 | Equality passes. A secondary count may have a different population from the primary. |

**Test feasibility.** First compute available_for_test_usd from remaining budget minus rollout alone. Compare estimated_cost_usd against that balance and separately check any testing allowance, unique inventory, and deadline. The proposal does not reduce unallocated_budget_usd. Use fits_deadline only for a stated result deadline. Preserve sample sizes, delivery duration, reporting lag and the exact date rule.

- Samples 636 and 637 both cost $50. They leave $60 and $30 after rollout, so one has $10 spare and the other affords $15 per arm, $20 short overall.
- Inline fee examples include case_121 ($27 × 2 + $6 = $60), case_153 ($24 × 2 + $12 = $60) and case_374 ($20 × 2 + $16 = $56).
- IKEA cases 50 and 88 use ad-limit_10 and ad-limit_13. The $22 × 2 + $6 quote requires 15 per arm at 18 per day with 34 available. January 28 as day zero + one delivery day + two reporting days reaches January 31.
- Cadbury cases 138 and 426 use ad-limit_22 and ad-limit_25. Both cost $46 and need one delivery day plus two review days. December 10 versus 11 starts give December 13 versus 14 for the same December 13 deadline.
- Postman cases 433 and 459 use ad-limit_698 and ad-limit_701. Standard costs $28 **total** and takes two delivery days plus two review days from February 22. Accelerated costs $22 total and reaches February 25 but requires 16 distinct users per arm. The approved rosters allow 17 versus 13. Throughput cannot fix a shortage of distinct people.

**Peers and evidence conflicts.** Seventeen of the 19 named engagement extracts resolve to peers. In cases 190 and 193, delivery_2071 and delivery_2078 point to CHAGEE ad_102 in ineligible scopes 1158 and 1163. The question names Gong cha Vietnam. Disclose the mismatch, keep the cited history attributed to CHAGEE and inspect peer ad_105 separately. Its deliveries 740 and 741 require independent comparability and cutoff checks. Case_275 instead asks for a new Renault still inspired by Ford Pro UK, with existing rollout spend stated separately.

**Media and language.** Case_236 needs the actual pickup selector and a segment. A file name cannot establish what appears when. Cases 638 and 639 differ on whether the top 76% crop is allowed or the whole storefront must run. In 388 and 455, ad_216 is English and ad_217 Telugu under en-IN. Read the signed body-copy requirement independently of the button. In 640 and 641 the assigned arms share te-IN, but check the actual English ad_85 and Telugu ad_189 or ad_190 and any other changes before attributing lift. In 642 and 643 the arms share es-US. The Spanish audit has 0 or 1 known misroutes plus two unresolved in a fixed 100. Bounds are 0–2% and 1–3%, leaving room for two or one more respectively under ≤2%. Only the former passes the worst-case check.

**Economics and forecasts.** Of 52 net-value requests, 36 supply outcome_value_usd, six give per-ad values in prose and ten use signed incentive economics. In case_36 the $22 and $25 contributions already include offer credits. In case_59 the July 24 cutoff permits ad-limit_737 and ad-limit_739, yielding $9.20 − $0.55 = $8.65 and $6.30 − $0.55 = $5.75 per order. Ignore the July 25 revision. Multiply by floor(booking price × historical qualifying count / historical spend), then subtract the $135 booking once. Leave the booking open if neither eligible option creates positive value. The volume-only blocks use the same floor calculation and retain the observed secondary check.

Cases 293 and 442 supply projections directly. Two $60 standalone buys give 20 orders and 4/40 = 10% combined uninstalls, but Seattle alone gives 3/20 = 15%. Case_442 adds a 12% market ceiling. The overlapping $100 bundle gives 17 orders, 1/12 and 1/18, or 2/30 combined. Check caps before booking and never prorate or stack that bundle. Put forecast counts under projected status and keep historical metrics distinct.

## 4. Three architecture options

These are design estimates, with no model run or selection. Each option would expose brief, delivery, comparison and creative retrieval tools through the solution API. Call counts include the stated evaluator, assume a cold media cache, one model request per indicated batch and no retries. Local queries, decoding and arithmetic cost zero model calls. The common media estimate is 60 stills in 10 batches of six plus 28 videos in one timestamped pass each, **38 VLM calls**. That assumes video-capable input or adequately sampled frames with original time labels. Audio-dependent claims need native audio or a separately counted transcription. A second targeted pass on every video would add 28 calls.

| Option | LLM and VLM responsibilities | Deterministic responsibilities | Estimated calls for 500 cases |
|---|---|---|---:|
| A. Batch interpretation, constrained solver | An LLM reads five isolated request packets per call, extracting typed obligations, source spans, comparability judgments, creative conditions and proposed test language. VLM indexes each asset with visible text, cues and times. | Assemble all candidate evidence, filter dates, execute typed constraints, calculate metrics, enumerate bookings, fill output from verified facts and conditional text, run rule checks. | 100 interpretation + 38 media + 100 independent semantic review batches of five = **238** |
| B. Per-case planning and writing | First LLM call picks evidence and explains which definitions and creative cues apply. VLM supplies cached observations. Second LLM call sees computed options and drafts the recommendation, comparisons, evidence details and rationale. | Resolve IDs, execute requested tools, check evidence spans, compute feasible options and financial/timing fields, bind numeric output to records and independently replay the decision. | 500 planning + 500 writing + 38 media + 500 single-case semantic reviews = **1,538** |
| C. Adaptive tool-using agent | LLM chooses follow-up queries, investigates conflicting snapshots, asks for close inspection and writes the plan. VLM supplies the shared index plus targeted clips or crops. Independent LLM critic checks unsupported inferences. | Enforce cutoff on every tool, retain rejected evidence reasons, compute and optimize with typed tools, enforce source scope, verify numbers and serialize. | Assuming 300 cases × 2 agent calls, 150 × 4 and 50 × 6, plus 38 media, 50 targeted VLM calls and 500 reviews = **2,088** |

- **A** minimizes calls and makes numeric replay simple. Batch mixing and missing constraint types are the risks. A missed exception can affect every similar case. A five-case review still needs five individually identifiable verdicts.
- **B** separates evidence selection from writing and makes per-case errors easier to locate. It pays for repeated context and can miss a clue if the first pass fails to request it. Unresolved references should trigger a targeted retry with its own usage entry.
- **C** can investigate the CHAGEE mismatch or a questionable crop in context. Latency and spend vary with tool turns. Bound the number of turns and require explicit unresolved findings when evidence runs out.

For all three, the evaluator should independently reconstruct the visible evidence set, check arm membership and reasoning, recalculate amounts and limit flags, and compare the answer against **each requested subquestion**. A numeric-only check would miss case_03's omission. Validate all 500 unique case IDs, the exact header, array types, null semantics and rollout balance. Keep the trace of tool inputs, selected and excluded record IDs, media references, decisions and review results. The submission needs one verdict per case in evaluation/evaluation.md, scored traces and evaluation/usage_report.md with actual calls, input/output tokens, per-model and total costs, and per-request averages from the final run. Call estimates alone cannot establish token cost.
