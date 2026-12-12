# Writer grounding and intent comparison

Prior CSV `9ee768b4bbe0694b48b1089e387a13385715ec797cae468490715b8d4357d83b` · final CSV `861a26826dd967e1bbd197629c1e870ce7bdbda459c3710ee30081e264020c7a`.

500 cases. 500 changed rows, 0 allocation changes, 0 balance changes and 0 changed metric arrays. 0 cases changed a creative clearance. 15 rows gained a creative recommendation and 15 lost one. [Full inspection ledger](creative-audit.md#visual-tool-calls).

## Changed allocations, clearances, creative coverage and signed tests

Amounts in USD. Signed tests use active limit records. The visual answers are quoted from the tool traces.

| Case | Before | After | Held after | Review or test | Evidence |
|---|---|---|---:|---|---|
| case_100 | ad_127 95, ad_128 65 | ad_127 95, ad_128 65 | 0.00 | Removed creative |  |
| case_103 | ad_55 108 | ad_55 108 | 22.00 | Added creative — Artwork tracing dimensions | ad_54.asset1 — Headline: 'AI costs. Clearer ownership.' Supporting line: 'See spend by team, project or key where available.' Dimensions named: team, project, key. Uncertainty: low.<br>ad_55.asset1 — Headline: 'AI spend changed. Know why.' Supporting line: 'Trace changes by provider and model.' Dimensions named: provider and model. Uncertainty: low, text clearly legible. |
| case_122 | ad_102 68, ad_101 71 | ad_102 68, ad_101 71 | 37.00 | Removed creative | ad_102.asset1 — Main cup in left polaroid, center-left, approx. 39% of image height and 26% width, fully visible, not cropped by polaroid or image edge. Light tan/beige drink body with white CHAGEE lettering; flat dark-brown cap; no distinct layers visible. Estimates uncertain.<br>ad_101.asset1 — Uncertain estimates: Cup 1 (left-center) ~31% H x ~24% W of image, fully inside polaroid, uncropped; green iced top, green-to-cream gradient. Cup 2 (right-center) ~32% H x ~25% W, fully inside, uncropped; dark brown cap, cream-over-green layers. |
| case_161 | ad_92 125 | ad_92 125 | 0.00 | Removed creative |  |
| case_162 | ad_75 155 | ad_75 155 | 0.00 | Added creative — Front plate reading 'KANGOO VAN' on the white van body | ad_75.asset1 — Front plate on van body reads 'KANGOO VAN'. No other text visible on the white van body; no text on the lower-right white diamond graphic. Uncertainty: moderate—small details may be illegible at this resolution.<br>ad_76.asset1 — Uncertain: No legible text discernible on white van body; front plate illegible. Other visible text (top-left overlay): 'RENAULT KANGOO' / 'E-TECH ELECTRIC', final letters partially obscured by building. |
| case_196 | ad_170 160 | ad_170 160 | 0.00 | Removed creative |  |
| case_224 | ad_97 45, ad_98 75 | ad_97 45, ad_98 75 | 10.00 | Added creative — copy first-order cue position |  |
| case_237 | ad_23 135 | ad_23 135 | 0.00 | Added creative — first-second on-screen wording | ad_21.asset1 [0,1000) ms — Top: 'Cadbury Secret Santa Postal Service'. Shutter: 'Cadbury Secret Santa', closed at 0ms, rising by 400ms; live person visible by 600-800ms behind open shutter. 'Send a free gift secretly' not visible. Uncertainty: low.<br>ad_23.asset1 [0,1000) ms — Illustrated graphic on purple background, no live person. By 800ms fully visible: 'Send a free gift secretly to someone special.' 'Cadbury Secret Santa' 'Search Cadbury Secret Santa'. Small bottom print uncertain. |
| case_251 | ad_183 160 | ad_183 160 | 0.00 | Removed creative |  |
| case_264 | ad_24 80, ad_25 60 | ad_24 80, ad_25 60 | 0.00 | Added creative — copy |  |
| case_313 | ad_81 95, ad_82 65 | ad_81 95, ad_82 65 | 0.00 | Added creative — copy order |  |
| case_320 | ad_117 55, ad_118 85 | ad_117 55, ad_118 85 | 10.00 | Added creative — opening copy |  |
| case_328 | ad_117 90, ad_118 60 | ad_117 90, ad_118 60 | 0.00 | Removed creative |  |
| case_352 | ad_28 69, ad_29 75 | ad_28 69, ad_29 75 | 71.00 | Added creative — first sentence of copy | ad_28.asset1 — 4 phones: lime-yellow mid-left, white upper-right, teal center-bottom, orange lower-left-center. 4 hands, 1 per phone. No phone cropped by frame (0%); all 4 hands cropped at left, right, or bottom edges. Uncertainty low; teal partly obscured.<br>ad_29.asset1 [0,12005) ms — Total 4 phones, all at 9604ms: checkered B/W left, striped light top-right, teal lower-right, white/yellow bottom; 4 hands/arms. Arms cropped L/R/bottom; white phone ~30% cropped bottom (uncertain). Bg: blank 0ms, 'Same phones. New plan.' 2401ms, blank 6000ms, AT&T 7203ms, $25 promo 9604ms. |
| case_355 | ad_187 130 | ad_187 130 | 0.00 | Removed creative |  |
| case_375 | ad_113 82, ad_114 48 | ad_113 82, ad_114 48 | 15.00 | Added creative — workflow check timing in copy |  |
| case_392 | ad_24 80, ad_25 45 | ad_24 80, ad_25 45 | 15.00 | Added creative — copy |  |
| case_399 | ad_123 155 | ad_123 155 | 0.00 | Removed creative |  |
| case_404 | ad_67 87, ad_68 58 | ad_67 87, ad_68 58 | 0.00 | Added creative — retailer availability sentence position |  |
| case_415 | ad_166 145 | ad_166 145 | 0.00 | Removed creative |  |
| case_433 | ad_24 110 | ad_24 110 | 30.00 | Signed test recalculated | ad-limit_698 — Standard costs $28 total, needs 24 assigned users per arm, has 30 available per arm in total, and delivers 12 per arm per day.<br>ad-limit_698 — Accelerated costs $22 total, needs 16 per arm, can deliver 16 per arm per day, and has 17 approved unique users per arm in total for the entire slot. |
| case_458 | ad_159 125 | ad_159 125 | 0.00 | Removed creative |  |
| case_459 | ad_24 110 | ad_24 110 | 30.00 | Signed test recalculated | ad_24.asset1 — Booklet cover title reads 'API Platform Engineering: From API Sprawl to Governed by Default'. No wording 'Financial Services' is visible on the cover; uncertainty low, text is legible.<br>ad_25.asset1 — Booklet cover title: 'Platform Engineering for Financial Services: From API Sprawl to Governed by Default'. Yes, 'Financial Services' wording is visible. Uncertainty: low.<br>ad-limit_701 — Standard costs $28 total, needs 24 assigned users per arm, has 30 available per arm in total, and delivers 12 per arm per day.<br>ad-limit_701 — Accelerated costs $22 total, needs 16 per arm, can deliver 16 per arm per day, and has 13 approved unique users per arm in total for the entire slot. |
| case_471 | ad_153 150 | ad_153 150 | 0.00 | Added creative — before Find the Stack Leatherette case for your phone model and pick the colour that suits you. |  |
| case_474 | ad_182 155 | ad_182 155 | 0.00 | Removed creative |  |
| case_500 | ad_139 75, ad_140 55 | ad_139 75, ad_140 55 | 0.00 | Added creative — copy |  |
| case_528 | ad_174 130 | ad_174 130 | 0.00 | Removed creative |  |
| case_541 | ad_139 130 | ad_139 130 | 0.00 | Added creative — opening line |  |
| case_550 | ad_145 125 | ad_145 125 | 0.00 | Removed creative |  |
| case_600 | ad_63 50, ad_64 80 | ad_63 50, ad_64 80 | 10.00 | Added creative — copy first-session sentence |  |
| case_628 | ad_81 60, ad_82 90 | ad_81 60, ad_82 90 | 10.00 | Removed creative |  |
| case_631 | ad_97 80, ad_98 50 | ad_97 80, ad_98 50 | 0.00 | Removed creative |  |

## All changed rows

| Case | Changed columns |
|---|---|
| case_36 | evidence_refs, rationale |
| case_37 | evidence_refs, rationale |
| case_38 | evidence_refs, rationale |
| case_41 | comparisons, evidence_refs, rationale |
| case_43 | evidence_refs, rationale |
| case_44 | evidence_refs, rationale |
| case_46 | evidence_refs, rationale |
| case_47 | comparisons, evidence_refs, rationale |
| case_48 | comparisons, evidence_refs, rationale |
| case_49 | evidence_refs, rationale |
| case_50 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_52 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_54 | evidence_refs, rationale |
| case_55 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_57 | evidence_refs, rationale |
| case_58 | comparisons, evidence_refs, rationale |
| case_59 | evidence_refs, rationale |
| case_60 | evidence_refs, rationale |
| case_61 | creative_recommendations, evidence_refs, rationale |
| case_62 | evidence_refs, rationale |
| case_63 | evidence_refs, rationale |
| case_64 | creative_recommendations, evidence_refs, rationale |
| case_65 | evidence_refs, rationale |
| case_67 | evidence_refs, rationale |
| case_68 | creative_recommendations, evidence_refs, rationale |
| case_70 | evidence_refs, rationale |
| case_71 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_72 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_73 | evidence_refs, rationale |
| case_74 | evidence_refs, rationale |
| case_75 | creative_recommendations, evidence_refs, rationale |
| case_76 | evidence_refs, rationale |
| case_77 | comparisons, evidence_refs, rationale |
| case_78 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_80 | comparisons, evidence_refs, rationale |
| case_81 | evidence_refs, rationale |
| case_82 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_83 | evidence_refs, rationale |
| case_85 | comparisons, evidence_refs, rationale |
| case_86 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_87 | evidence_refs, rationale |
| case_88 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_89 | comparisons, evidence_refs, rationale |
| case_90 | evidence_refs, rationale |
| case_91 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_93 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_94 | evidence_refs, rationale |
| case_99 | evidence_refs, rationale |
| case_100 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_101 | creative_recommendations, evidence_refs, rationale |
| case_102 | evidence_refs, rationale |
| case_103 | creative_recommendations, evidence_refs, rationale |
| case_106 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_107 | comparisons, evidence_refs, rationale |
| case_109 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_111 | evidence_refs, rationale |
| case_112 | comparisons, evidence_refs, rationale |
| case_113 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_114 | evidence_refs, rationale |
| case_115 | evidence_refs, rationale |
| case_116 | evidence_refs, rationale |
| case_117 | evidence_refs, rationale |
| case_118 | evidence_refs, rationale |
| case_119 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_121 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_122 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_123 | comparisons, evidence_refs, rationale |
| case_124 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_126 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_127 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_128 | comparisons, evidence_refs, rationale |
| case_129 | evidence_refs, rationale |
| case_131 | creative_recommendations, evidence_refs, rationale |
| case_132 | creative_recommendations, evidence_refs, rationale |
| case_133 | evidence_refs, rationale |
| case_134 | comparisons, evidence_refs, rationale |
| case_135 | evidence_refs, rationale |
| case_138 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_139 | evidence_refs, rationale |
| case_140 | evidence_refs, rationale |
| case_141 | evidence_refs, rationale |
| case_142 | evidence_refs, rationale |
| case_143 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_145 | evidence_refs, rationale |
| case_147 | evidence_refs, rationale |
| case_148 | evidence_refs, rationale |
| case_149 | evidence_refs, rationale |
| case_150 | evidence_refs, rationale |
| case_151 | evidence_refs, rationale |
| case_152 | evidence_refs, rationale |
| case_153 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_155 | evidence_refs, rationale |
| case_156 | rationale |
| case_157 | creative_recommendations, evidence_refs, rationale |
| case_158 | evidence_refs, rationale |
| case_160 | creative_recommendations, evidence_refs, rationale |
| case_161 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_162 | creative_recommendations, evidence_refs, rationale |
| case_164 | evidence_refs, rationale |
| case_165 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_166 | comparisons, evidence_refs, rationale |
| case_168 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_169 | evidence_refs, rationale |
| case_170 | creative_recommendations, evidence_refs, rationale |
| case_171 | creative_recommendations, evidence_refs, rationale |
| case_172 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_173 | evidence_refs, rationale |
| case_175 | evidence_refs, rationale |
| case_176 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_177 | evidence_refs, rationale |
| case_178 | evidence_refs, rationale |
| case_179 | evidence_refs, rationale |
| case_180 | evidence_refs, rationale |
| case_182 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_183 | evidence_refs, rationale |
| case_184 | comparisons, evidence_refs, rationale |
| case_188 | creative_recommendations, evidence_refs, rationale |
| case_189 | evidence_refs, rationale |
| case_190 | creative_recommendations, evidence_refs, rationale |
| case_191 | evidence_refs, rationale |
| case_192 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_193 | creative_recommendations, evidence_refs, rationale |
| case_195 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_196 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_197 | evidence_refs, rationale |
| case_198 | evidence_refs, rationale |
| case_199 | evidence_refs, rationale |
| case_200 | comparisons, evidence_refs, rationale |
| case_201 | evidence_refs, rationale |
| case_202 | evidence_refs, rationale |
| case_205 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_207 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_208 | evidence_refs, rationale |
| case_209 | evidence_refs, rationale |
| case_210 | evidence_refs, rationale |
| case_211 | evidence_refs, rationale |
| case_212 | evidence_refs, rationale |
| case_213 | evidence_refs, rationale |
| case_214 | evidence_refs, rationale |
| case_215 | evidence_refs, rationale |
| case_216 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_217 | evidence_refs, rationale |
| case_218 | evidence_refs, rationale |
| case_219 | comparisons, evidence_refs, rationale |
| case_221 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_222 | comparisons, evidence_refs, rationale |
| case_224 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_225 | evidence_refs, rationale |
| case_226 | evidence_refs, rationale |
| case_227 | evidence_refs, rationale |
| case_228 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_229 | creative_recommendations, evidence_refs, rationale |
| case_231 | evidence_refs, rationale |
| case_232 | evidence_refs, rationale |
| case_233 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_234 | evidence_refs, rationale |
| case_235 | evidence_refs, rationale |
| case_236 | creative_recommendations, evidence_refs, rationale |
| case_237 | creative_recommendations, evidence_refs, rationale |
| case_238 | evidence_refs, rationale |
| case_240 | evidence_refs, rationale |
| case_241 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_242 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_243 | evidence_refs, rationale |
| case_244 | comparisons, evidence_refs, rationale |
| case_245 | evidence_refs, rationale |
| case_246 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_247 | evidence_refs, rationale |
| case_249 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_250 | comparisons, evidence_refs, rationale |
| case_251 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_253 | evidence_refs, rationale |
| case_254 | evidence_refs, rationale |
| case_255 | evidence_refs, rationale |
| case_256 | evidence_refs, rationale |
| case_257 | creative_recommendations, evidence_refs, rationale |
| case_258 | evidence_refs, rationale |
| case_260 | evidence_refs, rationale |
| case_261 | evidence_refs, rationale |
| case_263 | evidence_refs, rationale |
| case_264 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_265 | evidence_refs, rationale |
| case_266 | evidence_refs, rationale |
| case_267 | creative_recommendations, evidence_refs, rationale |
| case_268 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_270 | evidence_refs, rationale |
| case_272 | evidence_refs, rationale |
| case_273 | evidence_refs, rationale |
| case_274 | evidence_refs, rationale |
| case_275 | creative_recommendations, evidence_refs, rationale |
| case_276 | creative_recommendations, evidence_refs, rationale |
| case_277 | evidence_refs, rationale |
| case_281 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_282 | evidence_refs, rationale |
| case_283 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_285 | evidence_refs, rationale |
| case_287 | evidence_refs, rationale |
| case_288 | evidence_refs, rationale |
| case_289 | evidence_refs, rationale |
| case_290 | evidence_refs, rationale |
| case_291 | evidence_refs, rationale |
| case_293 | evidence_refs, rationale |
| case_294 | comparisons, evidence_refs, rationale |
| case_295 | evidence_refs, rationale |
| case_296 | evidence_refs, rationale |
| case_297 | evidence_refs, rationale |
| case_298 | evidence_refs, rationale |
| case_299 | evidence_refs, rationale |
| case_300 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_302 | comparisons, evidence_refs, rationale |
| case_303 | creative_recommendations, evidence_refs, rationale |
| case_304 | creative_recommendations, evidence_refs, rationale |
| case_305 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_306 | evidence_refs, rationale |
| case_307 | evidence_refs, rationale |
| case_308 | evidence_refs, rationale |
| case_309 | evidence_refs, rationale |
| case_311 | evidence_refs, rationale |
| case_312 | evidence_refs, rationale |
| case_313 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_314 | evidence_refs, rationale |
| case_315 | evidence_refs, rationale |
| case_316 | evidence_refs, rationale |
| case_317 | comparisons, evidence_refs, rationale |
| case_318 | comparisons, evidence_refs, rationale |
| case_319 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_320 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_322 | evidence_refs, rationale |
| case_323 | evidence_refs, rationale |
| case_325 | evidence_refs, rationale |
| case_326 | creative_recommendations, evidence_refs, rationale |
| case_327 | evidence_refs, rationale |
| case_328 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_329 | evidence_refs, rationale |
| case_330 | evidence_refs, rationale |
| case_331 | creative_recommendations, evidence_refs, rationale |
| case_332 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_333 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_334 | evidence_refs, rationale |
| case_335 | evidence_refs, rationale |
| case_336 | evidence_refs, rationale |
| case_337 | comparisons, evidence_refs, rationale |
| case_339 | evidence_refs, rationale |
| case_340 | evidence_refs, rationale |
| case_342 | evidence_refs, rationale |
| case_343 | evidence_refs, rationale |
| case_346 | evidence_refs, rationale |
| case_347 | comparisons, evidence_refs, rationale |
| case_348 | evidence_refs, rationale |
| case_349 | evidence_refs, rationale |
| case_350 | evidence_refs, rationale |
| case_351 | evidence_refs, rationale |
| case_352 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_353 | rationale |
| case_354 | evidence_refs, rationale |
| case_355 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_358 | evidence_refs, rationale |
| case_359 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_360 | evidence_refs, rationale |
| case_361 | evidence_refs, rationale |
| case_362 | evidence_refs, rationale |
| case_364 | evidence_refs, rationale |
| case_365 | evidence_refs, rationale |
| case_366 | evidence_refs, rationale |
| case_367 | evidence_refs, rationale |
| case_370 | evidence_refs, rationale |
| case_371 | creative_recommendations, evidence_refs, rationale |
| case_372 | evidence_refs, rationale |
| case_374 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_375 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_376 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_377 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_378 | comparisons, evidence_refs, rationale |
| case_379 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_380 | evidence_refs, rationale |
| case_382 | evidence_refs, rationale |
| case_383 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_384 | creative_recommendations, evidence_refs, rationale |
| case_385 | evidence_refs, rationale |
| case_386 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_387 | evidence_refs, rationale |
| case_388 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_389 | evidence_refs, rationale |
| case_390 | evidence_refs, rationale |
| case_391 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_392 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_393 | comparisons, evidence_refs, rationale |
| case_394 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_395 | evidence_refs, rationale |
| case_396 | evidence_refs, rationale |
| case_397 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_398 | evidence_refs, rationale |
| case_399 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_400 | evidence_refs, rationale |
| case_401 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_402 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_404 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_406 | evidence_refs, rationale |
| case_407 | creative_recommendations, evidence_refs, rationale |
| case_408 | evidence_refs, rationale |
| case_409 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_411 | comparisons, evidence_refs, rationale |
| case_412 | comparisons, evidence_refs, rationale |
| case_413 | evidence_refs, rationale |
| case_414 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_415 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_416 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_417 | evidence_refs, rationale |
| case_418 | evidence_refs, rationale |
| case_419 | evidence_refs, rationale |
| case_421 | evidence_refs, rationale |
| case_422 | evidence_refs, rationale |
| case_423 | evidence_refs, rationale |
| case_424 | comparisons, evidence_refs, rationale |
| case_425 | evidence_refs, rationale |
| case_426 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_427 | comparisons, evidence_refs, rationale |
| case_429 | evidence_refs, rationale |
| case_430 | evidence_refs, rationale |
| case_431 | evidence_refs, rationale |
| case_432 | evidence_refs, rationale |
| case_433 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_434 | evidence_refs, rationale |
| case_435 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_436 | evidence_refs, rationale |
| case_437 | comparisons, evidence_refs, rationale |
| case_438 | comparisons, evidence_refs, rationale |
| case_440 | evidence_refs, rationale |
| case_441 | evidence_refs, rationale |
| case_442 | evidence_refs, rationale |
| case_443 | evidence_refs, rationale |
| case_444 | evidence_refs, rationale |
| case_446 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_447 | evidence_refs, rationale |
| case_448 | evidence_refs, rationale |
| case_449 | comparisons, evidence_refs, rationale |
| case_450 | evidence_refs, rationale |
| case_451 | creative_recommendations, evidence_refs, rationale |
| case_452 | creative_recommendations, evidence_refs, rationale |
| case_453 | evidence_refs, rationale |
| case_454 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_455 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_456 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_457 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_458 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_459 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_460 | evidence_refs, rationale |
| case_461 | evidence_refs, rationale |
| case_462 | evidence_refs, rationale |
| case_463 | evidence_refs, rationale |
| case_464 | evidence_refs, rationale |
| case_465 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_466 | evidence_refs, rationale |
| case_467 | evidence_refs, rationale |
| case_468 | evidence_refs, rationale |
| case_469 | evidence_refs, rationale |
| case_470 | evidence_refs, rationale |
| case_471 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_472 | evidence_refs, rationale |
| case_473 | evidence_refs, rationale |
| case_474 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_477 | evidence_refs, rationale |
| case_479 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_480 | evidence_refs, rationale |
| case_481 | evidence_refs, rationale |
| case_482 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_483 | evidence_refs, rationale |
| case_484 | evidence_refs, rationale |
| case_485 | evidence_refs, rationale |
| case_486 | comparisons, evidence_refs, rationale |
| case_487 | evidence_refs, rationale |
| case_488 | evidence_refs, rationale |
| case_490 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_491 | evidence_refs, rationale |
| case_492 | evidence_refs, rationale |
| case_494 | creative_recommendations, evidence_refs, rationale |
| case_495 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_497 | evidence_refs, rationale |
| case_498 | evidence_refs, rationale |
| case_499 | evidence_refs, rationale |
| case_500 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_501 | comparisons, evidence_refs, rationale |
| case_502 | evidence_refs, rationale |
| case_503 | comparisons, evidence_refs, rationale |
| case_505 | evidence_refs, rationale |
| case_507 | evidence_refs, rationale |
| case_510 | evidence_refs, rationale |
| case_512 | evidence_refs, rationale |
| case_513 | creative_recommendations, evidence_refs, rationale |
| case_514 | evidence_refs, rationale |
| case_515 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_516 | creative_recommendations, evidence_refs, rationale |
| case_517 | evidence_refs, rationale |
| case_518 | evidence_refs, rationale |
| case_519 | evidence_refs, rationale |
| case_520 | evidence_refs, rationale |
| case_521 | evidence_refs, rationale |
| case_522 | evidence_refs, rationale |
| case_523 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_525 | evidence_refs, rationale |
| case_526 | evidence_refs, rationale |
| case_528 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_529 | evidence_refs, rationale |
| case_531 | comparisons, evidence_refs, rationale |
| case_532 | evidence_refs, rationale |
| case_533 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_534 | evidence_refs, rationale |
| case_535 | evidence_refs, rationale |
| case_536 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_537 | evidence_refs, rationale |
| case_538 | evidence_refs, rationale |
| case_539 | comparisons, evidence_refs, rationale |
| case_541 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_542 | evidence_refs, rationale |
| case_543 | evidence_refs, rationale |
| case_544 | evidence_refs, rationale |
| case_545 | evidence_refs, rationale |
| case_546 | evidence_refs, rationale |
| case_547 | evidence_refs, rationale |
| case_548 | evidence_refs, rationale |
| case_550 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_551 | evidence_refs, rationale |
| case_552 | evidence_refs, rationale |
| case_553 | evidence_refs, rationale |
| case_554 | evidence_refs, rationale |
| case_555 | evidence_refs, rationale |
| case_556 | evidence_refs, rationale |
| case_557 | evidence_refs, rationale |
| case_559 | evidence_refs, rationale |
| case_561 | comparisons, evidence_refs, rationale |
| case_562 | evidence_refs, rationale |
| case_565 | comparisons, evidence_refs, rationale |
| case_567 | evidence_refs, rationale |
| case_568 | evidence_refs, rationale |
| case_569 | evidence_refs, rationale |
| case_570 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_571 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_572 | creative_recommendations, evidence_refs, rationale |
| case_573 | evidence_refs, rationale |
| case_574 | evidence_refs, rationale |
| case_575 | evidence_refs, rationale |
| case_576 | evidence_refs, rationale |
| case_577 | evidence_refs, rationale |
| case_578 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_579 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_580 | evidence_refs, rationale |
| case_581 | creative_recommendations, evidence_refs, rationale |
| case_582 | evidence_refs, rationale |
| case_584 | evidence_refs, rationale |
| case_585 | evidence_refs, rationale |
| case_586 | evidence_refs, rationale |
| case_587 | evidence_refs, rationale |
| case_588 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_589 | evidence_refs, rationale |
| case_590 | evidence_refs, rationale |
| case_591 | evidence_refs, rationale |
| case_592 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_593 | evidence_refs, rationale |
| case_595 | creative_recommendations, evidence_refs, rationale |
| case_596 | comparisons, evidence_refs, rationale |
| case_597 | evidence_refs, rationale |
| case_598 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_599 | creative_recommendations, evidence_refs, rationale |
| case_600 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_601 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_602 | evidence_refs, rationale |
| case_603 | evidence_refs, rationale |
| case_604 | evidence_refs, rationale |
| case_605 | evidence_refs, rationale |
| case_606 | evidence_refs, rationale |
| case_607 | evidence_refs, rationale |
| case_608 | evidence_refs, rationale |
| case_609 | evidence_refs, rationale |
| case_610 | creative_recommendations, evidence_refs, rationale |
| case_611 | evidence_refs, rationale |
| case_612 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_613 | comparisons, evidence_refs, rationale |
| case_614 | creative_recommendations, evidence_refs, rationale |
| case_617 | evidence_refs, rationale |
| case_618 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_619 | evidence_refs, rationale |
| case_620 | evidence_refs, rationale |
| case_621 | evidence_refs, rationale |
| case_622 | evidence_refs, rationale |
| case_624 | evidence_refs, rationale |
| case_625 | creative_recommendations, evidence_refs, rationale |
| case_626 | evidence_refs, rationale |
| case_627 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_628 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_629 | evidence_refs, rationale |
| case_631 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_632 | comparisons, evidence_refs, rationale |
| case_634 | evidence_refs, rationale |
| case_635 | evidence_refs, rationale |
| case_638 | creative_recommendations, comparisons, evidence_refs, rationale |
| case_639 | comparisons, evidence_refs, rationale |
| case_640 | comparisons, evidence_refs, rationale |
| case_641 | comparisons, evidence_refs, rationale |
| case_642 | comparisons, evidence_refs, rationale |
| case_643 | comparisons, evidence_refs, rationale |
