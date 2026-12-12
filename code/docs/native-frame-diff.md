# Native frame and creative coverage comparison

Prior CSV `5b35c221bb80446b41388448a2a310934b7ace6bf4608d53d6d6078303c57e04` · final CSV `9ee768b4bbe0694b48b1089e387a13385715ec797cae468490715b8d4357d83b`.

500 cases. 68 changed rows, 2 allocation changes, 2 balance changes and 0 changed metric arrays. 3 cases changed a creative clearance. 13 rows gained a creative recommendation and 0 lost one. [Full inspection ledger](creative-audit.md#visual-tool-calls).

## Changed allocations, clearances, creative coverage and signed tests

Amounts in USD. Signed tests use active limit records. The visual answers are quoted from the tool traces.

| Case | Before | After | Held after | Review or test | Evidence |
|---|---|---|---:|---|---|
| case_132 | None | ad_09 125 | 0.00 | ad_09 fail → pass, Added creative — Apple Watch close-up visual | ad_09.asset1 — Two watches, wider shot, not close-up; occupy ~80% width, ~35% height center. No edge cropping. Front watch right-center showing screen; rear watch left-center behind it. Dark brown/black mesh bands. Front screen: red heart, '62', graph. Rear back: green sensor glow. Uncertainty: % estimated. |
| case_138 | ad_21 58, ad_23 77 | ad_21 58, ad_23 77 | 46.00 | ad_23 pass → fail, Added creative — opening prompt | ad_21.asset1 [0,6059) ms — Live-action man centre behind window booth/counter, waist-up ~20-80%W,35-80%H, hidden start/end by blind; shelves/tree behind; Santa on sign. Text: 'Cadbury Secret Santa Postal Service','Cadbury Secret Santa','Send a free gift secretly','UK 18+ Ends 20/12/2026...'. Uncertainty: footer small.<br>ad_23.asset1 [0,10005) ms — Illustrated Santa head, absent 0ms, enters right-cropped, at ~22-78%w,28-62%h. No booth/counter/window; purple background. Text: Send a free gift secretly to someone special. Cadbury Secret Santa; Search Cadbury Secret Santa; UK 18+ Ends 20/12/2026, cadbury.co.uk. Uncertain: rest partly legible. |
| case_171 | ad_68 145 | ad_68 145 | 0.00 | Added creative — Picking up drinks for the weekend? Check whether the featured Red Bull multipack is available from your retailer. | ad_67.asset1 [0,6016) ms — 0-1.2s L:reddish♀ red jkt/antler;R:brown♂ yel/blu can;^2 rein(L Santa/glasses,R red waist).W bg,top lights,notes.3-3.6s ♀♂gone;rear tan rein ~85%,pink/wht stripe scarf,ant/can cropped;'Red Bull' LL@3.6s.4.8s blue+pink cans pink sleigh mid;'Red Bull gives you wiiings.' below.Unc:multipack<br>ad_68.asset1 [0,6016) ms — 0-1.2s L redhair F red jacket/antlers tan boot; R brownhair M yellow top blue pants dark shoes w/can on 2 reindeer; white bg top stringlights notes. 3-3.6s gone; rear reindeer ~40% crop top/R uncertain pink/wht striped scarf; 'Red Bull'. 4.8s 2 cans ctr pink sleigh; 'Red Bull gives you wiiings.' |
| case_233 | ad_28 96, ad_29 75 | ad_28 96, ad_29 75 | 44.00 | Added creative — copy eligibility invitation | ad_28.asset1 — 4 phones left-to-right: yellow, orange, teal, white. 4 hands holding them: left-yellow, right (yellow sleeve)-white, bottom-center-orange, bottom-right-teal. No phone cropped (0% outside); all hands cropped at frame edges. Uncertainty: center order approximate.<br>ad_29.asset1 [0,12005) ms — 9604ms: 4 phones: L-center black/white checkered, center green/white striped, bottom-center white/yellow, bottom-right teal. 4 hands/arms from L,R,bottom-R,bottom. White cropped bottom ~30-50% out (uncertain). 'Same phones. New plan.' by 2401ms; AT&T text+wave by 7203ms, absent 6000ms |
| case_257 | ad_63 140 | ad_63 140 | 0.00 | Added creative — INTRODUCING BATTLE ROYALE prominently visible artwork text | ad_63.asset1 — Center white bold 'BATTLE ROYALE', orange crown top-left, orange brackets top-right/bottom-left. Top orange bar black 'INTRODUCING'. Lower-right DraftKings+NFL logos. Mentions Battle Royale only, no how-it-works/first-session text. Portrait, ~25% frame, uncropped. Small print unsure.<br>ad_64.asset1 — Left white: 'THIS PLAYER WON $50,000 WITH ONE $3 LINEUP'; orange below. Top-right white panel: 'WINNING LINEUP!' 'NFL $700K Play Action Contest' 243.64 pts No 'Battle Royale'; winning lineup/$50,000/Play Action yes. Vertical; headline+panel ~35%; panel right cropped; print unclear. |
| case_267 | ad_47 120 | ad_47 120 | 0.00 | Added creative — copy audience and sizing message | ad_46.asset1 — Left: woman in profile, long reddish braids, black headband/top, hoop earring, hands on server; cropped ~50% at left/bottom. Right ~40% frame: stacked beige textured server units; dark rack center. Vertical 'NVIDIA' text on units' left edges. Text partly uncertain.<br>ad_47.asset1 — No people visible. Left ~55%: black server racks with beige panels and cables, cropped at left edge. Bottom-right ~40%: white grated floor. Top: fluorescent lights. Far center: dark glass doors. No legible text; small labels top-left illegible. Uncertainty low. |
| case_276 | ad_46 120 | ad_46 120 | 0.00 | Added creative — Planning an AI factory? | ad_46.asset1 — Woman left, profile right, black top, reddish braids, ~50%W×~96%H (arms ~99%W), cropped left/bottom. Right: stacked speckled beige-grey modules ~43%W×~100%H, cropped top/right/bottom; dark rack center/bottom. Vertical 'NVIDIA' on strips, partly obscured. Estimates uncertain.<br>ad_47.asset1 — No people. Black racks/beige panels left ~0-65%W,0-100%H, cropped L/T/B. White perforated floor bottom-right ~25-100%W,55-100%H, cropped R/B. Dark corridor/far doors ~65-100%W,25-55%H. Tiny illegible labels top-left; no readable signage. % uncertain. |
| case_433 | ad_24 110 | ad_24 110 | 30.00 | Signed test unchanged | ad-limit_698 — Standard costs $28 total, needs 24 assigned users per arm, has 30 available per arm in total, and delivers 12 per arm per day.<br>ad-limit_698 — Accelerated costs $22 total, needs 16 per arm, can deliver 16 per arm per day, and has 17 approved unique users per arm in total for the entire slot. |
| case_456 | None | ad_194 160 | 0.00 | ad_194 fail → pass | ad_194.asset1, ad_195.asset1 [9147,10789) ms — Outside top-left: 'Quick Share' fully legible/uncropped. Bottom overlay: 'Quick Share available...' partly legible. On-screen (~30% area): left 'Good afternoon', center 'Quick Share' popup/photo, icons incl. '22'; rest illegible, finger obscures later. Uncertain: fine text. |
| case_459 | ad_24 110 | ad_24 110 | 30.00 | Signed test unchanged | ad_24.asset1 — On booklet at right/lower-right, upper cover: Title 'API Platform Engineering:' Subtitle 'From API Sprawl to Governed by Default'. Cover ~0% cropped/obscured, fully in frame. Uncertainty low.<br>ad_25.asset1 — Guide cover (right side, lower-right) top text: Title 'Platform Engineering for Financial Services:' Subtitle 'From API Sprawl to Governed by Default'. Cover appears fully visible, ~0% cropped/obscured at edges; uncertainty low.<br>ad-limit_701 — Standard costs $28 total, needs 24 assigned users per arm, has 30 available per arm in total, and delivers 12 per arm per day.<br>ad-limit_701 — Accelerated costs $22 total, needs 16 per arm, can deliver 16 per arm per day, and has 13 approved unique users per arm in total for the entire slot. |
| case_536 | ad_204 140 | ad_204 140 | 0.00 | Added creative — opening title card | ad_204.asset1 [21915,24500) ms — Solid flat purple-blue background fills frame. Centered white sans-serif text, 3 lines: 'Start selling / in minutes with / payment links', mid-frame, ~65% width x ~18% height, highly readable, not cropped. Title card fully visible. Uncertainty: low.<br>ad_205.asset1 [21000,25800) ms — White background centered checkout UI: green 'Pay with link' top, email/payment fields below. Black pill overlays center-lower with readable white text CAN PAY / METHOD / PREFER / WALLETS, / PAYMENT, obscuring some text. No purple-blue title card, person, or graphs. Low uncertainty. |
| case_572 | ad_131 120 | ad_131 120 | 0.00 | Added creative — Use the sandbox exercise to take your first campaign from draft to published. | ad_131.asset1 — Left-center text: 'Cut the bull$pend.' above 'Linked' + 'in' logo. Man right reclining in large sage-green curved chair (~70% frame), red sweater, navy pants, black shoes top-left, holding gray laptop/tablet. Text ~15%, person ~25%. Edge crop loses shoes/head/chair. Uncertain device type.<br>ad_132.asset1 — 'Cut the bull$pend.' left-mid ~15%; 'Linked[in]' below. Woman center-right ~35%, blonde, rust sweater, gold necklaces, right up, left by white mug. Bottom ~20%: steaming flask/beans, brown tray left; mug right; stone/lemon right. Blurred person left. Tight crop loses text/tray/mug. Uncertain bg. |
| case_581 | ad_67 145 | ad_67 145 | 0.00 | Added creative — festive montage and retailer availability copy | ad_67.asset1 [0,6016) ms — 0/1203ms:W red/antlers L,M yellow/blue R blue can;2 reindeer L Santa/sunglasses/red collar,R red/bells;string lights+notes~85% 3000/3609ms:deer pink/white-striped scarf can cropped R,~90%;'Red Bull' 4812ms:blue Zero+pink cans pink sleigh~40%;'Red Bull gives you wiiings.' Uncertain%.<br>ad_68.asset1 [0,6016) ms — 0-1203ms:2 ppl red-jkt/white/antlers; yellow/blue-jeans holding can center +2 rein red-collar/hat, red-waist; string lights, notes; ~85%, uncropped. 3000ms cropped rein back red-white striped scarf. 3609ms 'Red Bull'. 4812ms 2 cans pink sleigh 'Red Bull gives you wiiings.' Uncertain4812-6016. |
| case_595 | ad_71 150 | ad_71 150 | 0.00 | Added creative — In Panchvati, Nashik? Visit the Amul Scooping Parlour and pick a flavour at the counter. | ad_71.asset1 — Top-center fascia: 'Amul अमूल' on dark blue; red badge 'Ice-cream Parlour'. Interior right: 'The Taste of India'. Bottom-center address: 'PLOT NO.-29,GUTTA NO-170,MAHAVEER NAGAR CIDCO WALUJ MAHANAGAR ,SAMBHAJINAGAR,MAHARASHTRA-431136'. Uncertainty: low for these texts.<br>ad_72.asset1 — Storefront top-center: 'Amul'; small signs left/right under awning: 'Amul Milk'. Bottom-center below pin: 'AMUL PARLOUR NOW OPEN AT' / 'VIDYA NAGAR, NANDKHEDA ROAD, PARBHANI, MAHARASHTRA -431401'. Uncertainty: low, text clearly legible. |
| case_610 | ad_123 155 | ad_123 155 | 0.00 | Added creative — Blue Bose Sport Open Earbuds and visible text 'Flex a cool hue BOSE Sport Open Earbuds' | ad_123.asset1 — Two matte dark-blue open-ear loop earbuds, one top-panel upper-right (~5%W x 3%H) and one bottom-panel right-center (~12%W x 8%H), both visible, not cropped; loop wraps ear. Text: 'Flex a cool hue', 'BOSE', 'Sport Open Earbuds'. No 'Coastal Collection' visible. Shade uncertain.<br>ad_124.asset1 [0,13141) ms — Uncertain shades. F1 pale-blue/white matte over-ear headphones right-center ~35% uncropped; left white/dark cases orange accents, 2 dark loop open-ear earbuds. F2-5 model wears same, cropped. Text: BOSE; COASTAL LIMITED-EDITION COLLECTION; Soak up; QuietComfort Headphones (2nd Gen) |
| case_625 | ad_76 128 | ad_76 128 | 27.00 | Added creative — RENAULT KANGOO E-TECH ELECTRIC artwork lettering | ad_75.asset1 — Top-left above van: 'RENAULT' / 'KANGOO VAN'. On front plate: 'KANGOO VAN'. No lettering cropped at edges; 0% cut off. Uncertainty: low, plate text small but legible.<br>ad_76.asset1 — Upper-left above van: 'RENAULT KANGOO / E-TECH ELECTRIC'. No legible van-body text; front plate illegible. Not cropped by outer frame (0%); uncertain if final O/C partially obscured by building. |

## All changed rows

| Case | Changed columns |
|---|---|
| case_61 | creative_recommendations, evidence_refs, rationale |
| case_64 | creative_recommendations, evidence_refs, rationale |
| case_71 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_86 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_126 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_127 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_132 | allocations, unallocated_budget_usd, creative_recommendations, evidence_refs, rationale |
| case_138 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_150 | evidence_refs, rationale |
| case_157 | creative_recommendations, evidence_refs, rationale |
| case_171 | creative_recommendations, evidence_refs, rationale |
| case_192 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_201 | evidence_refs, rationale |
| case_212 | evidence_refs, rationale |
| case_216 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_228 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_233 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_236 | creative_recommendations, evidence_refs, rationale |
| case_237 | evidence_refs, rationale |
| case_242 | creative_recommendations, evidence_refs, rationale |
| case_246 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_249 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_257 | creative_recommendations, evidence_refs, rationale |
| case_258 | evidence_refs, rationale |
| case_267 | creative_recommendations, evidence_refs, rationale |
| case_268 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_276 | creative_recommendations, evidence_refs, rationale |
| case_291 | evidence_refs, rationale |
| case_304 | creative_recommendations, evidence_refs, rationale |
| case_330 | evidence_refs, rationale |
| case_334 | evidence_refs, rationale |
| case_352 | comparisons, evidence_refs, rationale |
| case_353 | evidence_refs, rationale |
| case_376 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_379 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_380 | evidence_refs, rationale |
| case_391 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_394 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_397 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_407 | creative_recommendations, evidence_refs, rationale |
| case_426 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_430 | evidence_refs, rationale |
| case_435 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_442 | evidence_refs, rationale |
| case_451 | creative_recommendations, evidence_refs, rationale |
| case_452 | creative_recommendations, evidence_refs, rationale |
| case_454 | creative_recommendations |
| case_456 | allocations, unallocated_budget_usd, creative_recommendations, comparisons, evidence_refs, rationale |
| case_472 | evidence_refs, rationale |
| case_505 | evidence_refs, rationale |
| case_516 | creative_recommendations, evidence_refs, rationale |
| case_536 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_544 | evidence_refs, rationale |
| case_546 | evidence_refs, rationale |
| case_556 | evidence_refs, rationale |
| case_572 | creative_recommendations, evidence_refs, rationale |
| case_581 | creative_recommendations, evidence_refs, rationale |
| case_584 | evidence_refs, rationale |
| case_585 | evidence_refs, rationale |
| case_588 | creative_recommendations |
| case_591 | evidence_refs, rationale |
| case_595 | creative_recommendations, evidence_refs, rationale |
| case_605 | evidence_refs, rationale |
| case_610 | creative_recommendations, evidence_refs, rationale |
| case_612 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_614 | creative_recommendations, evidence_refs, rationale |
| case_625 | creative_recommendations, evidence_refs, rationale |
| case_627 | creative_recommendations, comparisons, evidence_refs, rationale |
