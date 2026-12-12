# Inspection and pricing comparison

Prior CSV `1642ef56aa9be49c163ac955dcc464b8ee4997dac095477bbcf0e8fb36b9b779` · final CSV `5b35c221bb80446b41388448a2a310934b7ace6bf4608d53d6d6078303c57e04`.

500 cases. 107 changed rows, 2 allocation changes, 2 balance changes and 0 changed metric arrays. 5 cases changed a creative clearance. [Full inspection ledger](creative-audit.md#visual-tool-calls).

## Changed allocations, clearances, signed tests and requested cases

Amounts in USD. The two signed tests use active limit records. The visual answers are quoted from the tool traces.

| Case | Before | After | Held after | Review or test | Evidence |
|---|---|---|---:|---|---|
| case_52 | ad_71 150 | ad_71 150 | 0.00 | ad_167 fail → pass | ad_167.asset1, ad_71.asset1 — Top 76% (approx.): Amul logo, storefront with 'Amul अमूल'/'Ice-cream Parlour' signs, interior, and 'YOUR FAVOURITE FLAVOURS, NOW CLOSER TO YOU.' Bottom 24%: small icon, 'PLOT NO.-29...SAMBHAJINAGAR...' address, orange circle. Address is below 76% line; not in top-76% crop. |
| case_93 | ad_214 155 | ad_214 155 | 0.00 | Unchanged | ad_214.asset1 — Both appear black. Left foreground phone shows matte black back with Apple logo, overlapping right phone behind it. Right phone has black frame/bezel. Its screen is dark gray/black with thin white outlined abstract curved stacked shapes. Exact finish uncertain.<br>ad_215.asset1 — Left foreground: back, light silver-white matte body, metallic frame, Apple logo center. Right background: front, silver frame/black bezel, overlapped on left by left phone. Screen: white/light-gray, abstract overlapping rounded shapes, glowing outlines. Color name uncertain. |
| case_132 | ad_09 125 | None | 125.00 | ad_09 pass → fail | ad_09.asset1 — Two watches, wider shot, not close-up; occupy ~80% width, ~35% height center. No edge cropping. Front watch right-center showing screen; rear watch left-center behind it. Dark brown/black mesh bands. Front screen: red heart, '62', graph. Rear back: green sensor glow. Uncertainty: % estimated. |
| case_138 | ad_21 58, ad_23 77 | ad_21 58, ad_23 77 | 46.00 | ad_23 fail → pass | ad_21.asset1 [0,6059) ms — Live-action man mid-interval, waist-up, centered ~25-75%W, 35-85%H in purple booth window/counter; shelves, lit tree behind. Santa icon top-right. Text: 'Cadbury Secret Santa Postal Service', 'Cadbury Secret Santa', held 'Send a free gift secretly'. Print illegible; date/location uncertain.<br>ad_23.asset1 [0,10005) ms — Illustrated Santa: absent 0ms; right-cropped ~65-100%W,28-62%H 2-4s; centered ~25-75%W,28-62%H 6-8s, shushing. No booth/counter/window; purple bg. Text: Send a free gift secretly to someone special. Cadbury Secret Santa. Search Cadbury Secret Santa. Tiny print illegible; dates uncertain. |
| case_380 | ad_21 135 | ad_21 135 | 0.00 | ad_23 fail → pass | ad_21.asset1 [0,6059) ms — No Greater London location signage, signature, or QR graphic visible. Poster text: 'Cadbury Secret Santa Postal Service' top, 'Send a free gift secretly' held center. Window/poster ~70% of frame. QR mentioned only in tiny bottom text; uncertainty high.<br>ad_23.asset1 [0,10005) ms — No Greater London signed poster, location signage, or QR code graphic visible. Purple poster fills ~100% of frame. Text: 'Cadbury Secret Santa'; 'Search Cadbury Secret Santa'; 'Send a free gift secretly to someone special.' Small print mentions QR code, none shown. Uncertainty: low. |
| case_409 | ad_212 120 | ad_212 120 | 0.00 | Unchanged | ad_212.asset1 — White dresser tilted ~15° left, angled, off floor/wall. Drawers open top~30%,2nd~50%,3rd~40%,bottom~60%. Woman right, right hand on dresser, left raised pointing. Top: lamp, frame, teddy, plant, green ball. No readable text, no edge crops. Uncertainty: estimates approx.<br>ad_213.asset1 — TL text: 'Anchoring furniture keeps homes safer'. Dresser back-L, upright/flush wall/floor; visible drawers closed, R hidden by woman (uncertain). Woman fg R standing, drill chest pointing L to dresser. Child BL front seated floor w/ blocks. Woman feet ~100% cropped bottom; blocks ~20% cropped BL. |
| case_433 | ad_24 110 | ad_24 110 | 30.00 | Signed test inventory recalculated | ad-limit_698 — Standard costs $28 total, needs 24 assigned users per arm, has 30 available per arm in total, and delivers 12 per arm per day<br>ad-limit_698 — Accelerated costs $22 total, needs 16 per arm, can deliver 16 per arm per day, and has 17 approved unique users per arm in total for the entire slot |
| case_452 | ad_72 150 | ad_72 150 | 0.00 | Unchanged | ad_71.asset1 — Bottom-center, white on dark blue: 'PLOT NO.-29,GUTTA NO-170,MAHAVEER NAGAR CIDCO WALUJ MAHANAGAR,SAMBHAJINAGAR,MAHARASHTRA-431136'. Storefront top-center ~70%w x35%h: glass, blue Amul fascia, red Ice-cream Parlour badge, orange/blue chairs/tables inside. Uncertainty: interior text unclear.<br>ad_72.asset1 — Bottom centre: 'AMUL PARLOUR NOW OPEN AT VIDYA NAGAR, NANDKHEDA ROAD, PARBHANI, MAHARASHTRA -431401'. Storefront centre, ~55% wide x ~40% high (~1/4 frame): red Amul sign, striped awning, Amul Milk signs, open shelves/products, 2 red-uniform staff. Uncertainty: low. |
| case_456 | ad_194 160 | None | 160.00 | ad_194 pass → fail | ad_194.asset1, ad_195.asset1 [9147,10789) ms — Overlay top-left: 'Quick Share' fully legible/uncropped; bottom disclaimer small/blurry. On-screen (phone ~35% frame, center, uncropped): popup 'Quick Share', left 'Good afternoon', '75°', '22'—small/blurry, not fully legible. Also icons/dock, central person photo. High uncertainty on-screen. |
| case_459 | ad_24 110 | ad_24 110 | 30.00 | Signed test inventory recalculated | ad_24.asset1 — On booklet at right/lower-right, upper cover: Title 'API Platform Engineering:' Subtitle 'From API Sprawl to Governed by Default'. Cover ~0% cropped/obscured, fully in frame. Uncertainty low.<br>ad_25.asset1 — Guide cover (right side, lower-right) top text: Title 'Platform Engineering for Financial Services:' Subtitle 'From API Sprawl to Governed by Default'. Cover appears fully visible, ~0% cropped/obscured at edges; uncertainty low.<br>ad-limit_701 — Standard costs $28 total, needs 24 assigned users per arm, has 30 available per arm in total, and delivers 12 per arm per day<br>ad-limit_701 — Accelerated costs $22 total, needs 16 per arm, can deliver 16 per arm per day, and has 13 approved unique users per arm in total for the entire slot |
| case_638 | ad_188 150 | ad_188 150 | 0.00 | Unchanged | ad_188.asset1, ad_71.asset1 — Address text is near bottom, approx. 82-90% down in dark blue section. Bottom 24% (76-100%) shows address lines, part of small ice-cream icon, and orange circle at bottom center. If cropped at 76%, no address would remain visible. Percentages estimated. |
| case_639 | None | None | 150.00 | Unchanged | ad_188.asset1, ad_71.asset1 — Bottom-center, blue lower section, fully visible: 'PLOT NO.-29,GUTTA NO-170,MAHAVEER NAGAR CIDCO WALUJ MAHANAGAR ,SAMBHAJINAGAR,MAHARASHTRA-431136'. Side/bottom decorative circles cropped at edges; address not. Uncertainty: low, minor spacing ambiguity. |

## All changed rows

| Case | Changed columns |
|---|---|
| case_37 | evidence_refs, rationale |
| case_52 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_61 | creative_recommendations, evidence_refs, rationale |
| case_64 | creative_recommendations, evidence_refs, rationale |
| case_71 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_75 | creative_recommendations, evidence_refs, rationale |
| case_78 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_86 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_93 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_101 | creative_recommendations, evidence_refs, rationale |
| case_103 | evidence_refs, rationale |
| case_122 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_126 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_127 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_132 | allocations, unallocated_budget_usd, creative_recommendations, evidence_refs, rationale |
| case_138 | comparisons, evidence_refs, rationale |
| case_150 | evidence_refs, rationale |
| case_153 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_156 | evidence_refs, rationale |
| case_157 | creative_recommendations, evidence_refs, rationale |
| case_162 | evidence_refs, rationale |
| case_171 | creative_recommendations, evidence_refs, rationale |
| case_182 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_188 | creative_recommendations, evidence_refs, rationale |
| case_192 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_201 | evidence_refs, rationale |
| case_212 | evidence_refs, rationale |
| case_216 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_228 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_233 | comparisons, evidence_refs, rationale |
| case_236 | creative_recommendations, evidence_refs, rationale |
| case_237 | evidence_refs, rationale |
| case_241 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_242 | creative_recommendations, evidence_refs, rationale |
| case_246 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_249 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_257 | creative_recommendations, evidence_refs, rationale |
| case_258 | evidence_refs, rationale |
| case_261 | evidence_refs, rationale |
| case_265 | evidence_refs, rationale |
| case_267 | creative_recommendations, evidence_refs, rationale |
| case_268 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_276 | evidence_refs, rationale |
| case_291 | evidence_refs, rationale |
| case_303 | creative_recommendations, evidence_refs, rationale |
| case_304 | creative_recommendations, evidence_refs, rationale |
| case_305 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_330 | evidence_refs, rationale |
| case_334 | evidence_refs, rationale |
| case_352 | comparisons, evidence_refs, rationale |
| case_353 | evidence_refs, rationale |
| case_374 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_376 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_379 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_380 | evidence_refs, rationale |
| case_388 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_391 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_394 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_397 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_407 | creative_recommendations, evidence_refs, rationale |
| case_409 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_419 | evidence_refs, rationale |
| case_426 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_430 | evidence_refs, rationale |
| case_433 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_435 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_442 | evidence_refs, rationale |
| case_446 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_451 | creative_recommendations, evidence_refs, rationale |
| case_452 | creative_recommendations, evidence_refs, rationale |
| case_454 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_456 | allocations, unallocated_budget_usd, creative_recommendations, comparisons, evidence_refs, rationale |
| case_457 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_459 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_463 | evidence_refs, rationale |
| case_472 | evidence_refs, rationale |
| case_490 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_505 | evidence_refs, rationale |
| case_513 | creative_recommendations, evidence_refs, rationale |
| case_516 | creative_recommendations, evidence_refs, rationale |
| case_529 | evidence_refs, rationale |
| case_536 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_537 | evidence_refs, rationale |
| case_544 | evidence_refs, rationale |
| case_546 | evidence_refs, rationale |
| case_552 | evidence_refs, rationale |
| case_556 | evidence_refs, rationale |
| case_572 | creative_recommendations, evidence_refs, rationale |
| case_575 | evidence_refs, rationale |
| case_579 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_581 | evidence_refs, rationale |
| case_584 | evidence_refs, rationale |
| case_585 | evidence_refs, rationale |
| case_588 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_591 | evidence_refs, rationale |
| case_592 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_595 | creative_recommendations, evidence_refs, rationale |
| case_598 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_605 | evidence_refs, rationale |
| case_610 | creative_recommendations, evidence_refs, rationale |
| case_612 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_614 | creative_recommendations, evidence_refs, rationale |
| case_620 | evidence_refs, rationale |
| case_625 | creative_recommendations, evidence_refs, rationale |
| case_627 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_638 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_639 | comparisons, evidence_refs, rationale |
