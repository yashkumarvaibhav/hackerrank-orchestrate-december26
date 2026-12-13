# Generation changes from fd3c3de

Exact cell comparison across 500 requests. A row may change in several columns.

| Column | Changed rows |
|---|---:|
| case_id | 0 |
| allocations_json | 1 |
| unallocated_budget_usd | 1 |
| decision_metrics_json | 0 |
| creative_recommendations_json | 39 |
| comparisons_json | 36 |
| evidence_refs_json | 44 |
| rationale | 44 |

## Zoom comparison

For each zoomed case the planner also ran with zoom disabled. The table compares creative clearance votes. Crop coordinates are percentages from the left and top edges in left, top, right, bottom order. Readings are verbatim model observations.

| Case | Crop | Enlarged read | Change in clearance |
|---|---|---|---|
| case_268 | central modal dialog area (25, 25, 75, 75) | Clearest small heading: 'New automation' at top-left of the white modal, below the large cropped 'repeat.' text and above the 'Name' field. Confidence high; legible in later frames, blurry earlier. | Unchanged |
| case_402 | foreground can in lower center (25, 50, 75, 100) | No legible heading/text visible in crops; only dancing animal illustrations, musical notes, and partial feet/shoes at top. Tiny shoe marks are illegible and not a heading. Confidence high: no heading present. | Unchanged |
| case_404 | foreground can in lower center (25, 50, 75, 100) | No legible heading/text visible in crops; only dancing animal illustrations, musical notes, and partial feet/shoes at top. Tiny shoe marks are illegible and not a heading. Confidence high: no heading present. | Unchanged |
| case_456 | central in-screen card header (25, 25, 75, 75) | Central white popup, top-left heading reads 'Quick Share' (moderate confidence, blurry). Distinct from illegible subtext below it and separate 'Good afternoon' widget at left. | ad_194 fail to pass |
| case_639 | address text near bottom left (2, 79, 99, 94) | Upper-center top line: 'PLOT NO.-29,GUTTA NO-170,MAHAVEER NAGAR CIDCO'. Distinct second line below: 'WALUJ MAHANAGAR ,SAMBH AJINAGAR,MAHARASHTRA-431136'. Partial orange shape at bottom center. Confidence high. | Unchanged |

## Visual tests

The interval identifies inspected source footage. It does not imply delivery or playback.

| Case | Ad | Window | Single varied element |
|---|---|---|---|
| case_82 | ad_136 | 00:00–00:00.96 | 00:00–00:00.96 — Add an early overlay to show a passing test result before the demo preview over the inspected opening medium shot |
| case_100 | ad_128 | 00:00–00:01 | 00:00–00:01 — grouped presentation of the featured products instead of an isolated first-flavor shot in the opening, changing only the grouping with people, action, setting, framing and duration identical |
| case_138 | ad_21 | 00:00–00:06.059 | 00:00–00:06.059 — Add earlier prompt to find a participating poster, 'Look out for a poster near you…', as a new early overlay over the live-action man behind the window booth/counter in the opening shot |
| case_143 | ad_114 | 00:00–00:01 | 00:00–00:01 — Add early overlay 'Check the starter workflow before you publish' (workflow check) over the centered static shot |
| case_165 | ad_136 | 00:00–00:00.96 | show a passing test result before the demo preview as an early overlay in the 00:00–00:00.96 medium shot, keeping the same action and setting |
| case_195 | ad_128 | 00:00–00:01 | Replace the isolated first-flavor shot solo Salted Caramel bar opening with a grouped presentation of the featured products in the 00:00–00:01 close-up, keeping people, action, setting, framing and duration identical |
| case_313 | ad_81 | 00:00–00:02.669 | 00:00–00:02.669 — Add an early overlay with the ZIP availability check wording 'check delivery for your ZIP code' over the opening wide shot before any basket example |
| case_320 | ad_118 | 00:00–00:00.4 | 00:00–00:00.4 — first shot framing to show the ear fit |
| case_328 | ad_118 | 00:00–00:00.4 | 00:00–00:00.4 — show the ear fit in the first shot by tightening framing to the ear in the same turn-to-camera action |
| case_375 | ad_114 | 00:00–00:01 | Add early overlay 'Check the starter workflow before you publish' over the 00:00–00:01 inspected action so the workflow check appears early |
| case_386 | ad_108 | 00:00–00:03.95 | Add an early overlay showing test mode before the first payment interaction over the inspected opening action in 00:00–00:03.95 |
| case_402 | ad_67 | 00:00–00:02.68 | Add early overlay so retailer availability appear before the festive montage over the dancing animal illustrations at 00:00–00:02.68 |
| case_404 | ad_67 | 00:00–00:02.68 | Add overlay so retailer availability appear before the festive montage over the 00:00–00:02.68 dancing animal illustrations |
| case_416 | ad_108 | 00:00–00:03.95 | Add an early overlay so test mode be shown before the first payment interaction over the inspected action in 00:00–00:03.95 |
| case_426 | ad_21 | 00:00–00:06.059 | 00:00–00:06.059 — Add 'Look out for a poster near you…' as an early poster instructions overlay over the man behind the window with the purple card |
| case_533 | ad_42 | 00:09.147–00:10.789 | Vary the shot order only in the inspected window 00:09.147–00:10.789, keeping the caption unchanged: move hands holding a large-screen device horizontally, right index finger taps the central Quick Share popup with a photo, to the opening to show the exact workflow earlier |
| case_618 | ad_42 | 00:09.147–00:10.789 | showing the exact workflow earlier: move 00:09.147–00:10.789 footage showing hands holding large-screen device horizontally, central Quick Share popup with photo, and right index finger taps popup to the opening, vary order only with no new overlay, caption or wording |
| case_628 | ad_81 | 00:00–00:02.669 | Add early ZIP availability check overlay ('check delivery for your ZIP code') over the 00:00–00:02.669 opening wide shot before the basket example |

## Second named variants

| Case | Requested | Previous control | New control |
|---|---|---|---|
| case_82 | ad_136 | ad_135 | ad_136 |
| case_143 | ad_114 | ad_114 | ad_114 |
| case_165 | ad_136 | ad_135 | ad_136 |
| case_207 | ad_132 | ad_132 | ad_132 |
| case_221 | ad_140 | ad_139 | ad_140 |
| case_264 | ad_25 | ad_25 | ad_25 |
| case_332 | ad_47 | ad_47 | ad_47 |
| case_333 | ad_71 | ad_71 | ad_71 |
| case_375 | ad_114 | ad_114 | ad_114 |
| case_383 | ad_86 | ad_86 | ad_86 |
| case_386 | ad_108 | ad_108 | ad_108 |
| case_392 | ad_25 | ad_25 | ad_25 |
| case_401 | ad_47 | ad_47 | ad_47 |
| case_416 | ad_108 | ad_108 | ad_108 |
| case_495 | ad_132 | ad_131 | ad_132 |
| case_500 | ad_140 | ad_140 | ad_140 |
| case_515 | ad_71 | ad_71 | ad_71 |
| case_523 | ad_86 | ad_86 | ad_86 |

## Changed rows

| Case | Changed columns |
|---|---|
| case_37 | evidence_refs_json, rationale |
| case_82 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_93 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_100 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_138 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_143 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_157 | creative_recommendations_json, evidence_refs_json, rationale |
| case_165 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_195 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_207 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_221 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_242 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_264 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_268 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_303 | creative_recommendations_json, evidence_refs_json, rationale |
| case_313 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_320 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_326 | creative_recommendations_json, evidence_refs_json, rationale |
| case_328 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_332 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_333 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_375 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_383 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_386 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_392 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_401 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_402 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_404 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_416 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_426 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_454 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_456 | allocations_json, unallocated_budget_usd, creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_495 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_500 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_515 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_523 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_533 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_546 | evidence_refs_json, rationale |
| case_556 | evidence_refs_json, rationale |
| case_575 | evidence_refs_json, rationale |
| case_599 | creative_recommendations_json, evidence_refs_json, rationale |
| case_618 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_628 | creative_recommendations_json, comparisons_json, evidence_refs_json, rationale |
| case_639 | comparisons_json, evidence_refs_json, rationale |
