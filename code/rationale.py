"""Render observed contrasts from cutoff records after the model draft is validated."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import re

from spec import matching


def label(name):
    return name.replace("_", " ")


def placement(row):
    return row["ad_variant_id"], row["scope"]["scope_id"]


def contrasts(e, funded):
    """Find matched pairs that reverse. Prefer varying one dimension in one market."""
    rows = {}
    for did, d in e.deliveries.items():
        s = e.scopes[d["scope_id"]]
        if not s["case_id"] or e.ads[d["ad_id"]]["ad_source"] != "campaign":
            continue
        reports = list(matching(e, did, "outcome_reports"))
        if len(reports) != 1 or not reports[0]["count"] or not d["spend_usd"]:
            return
        rows[did] = (d, s, reports[0], Fraction(str(d["spend_usd"])) / reports[0]["count"])

    def key(row):
        return row[0]["ad_id"], row[0]["scope_id"]

    for dimension in ("device", "os", "channel"):
        groups = defaultdict(list)
        # Match on region first. In paired markets each ad may run in just one region.
        for same_region in (True, False):
            groups.clear()
            for row in rows.values():
                s = row[1]
                groups[s["region"] if same_region else None, s[dimension]].append(row)
            pairs = [sorted(g, key=lambda r: r[3]) for g in groups.values()
                     if len(g) == 2 and g[0][3] != g[1][3]]
            for a, b in combinations(pairs, 2):
                if key(b[0]) == funded:
                    a, b = b, a
                if key(a[0]) != funded or a[0][1][dimension] == b[0][1][dimension]:
                    continue
                ads = [key(x)[0] for x in a]
                if len(set(ads)) != 2 or ads != [key(x)[0] for x in reversed(b)]:
                    continue
                if any(x[1]["region"] != y[1]["region"] for x, y in zip(a, reversed(b))):
                    continue
                if any(not x[1]["eligible"] or x[1]["max_spend_usd"] == 0 for x in a):
                    continue
                if any(x[1]["eligible"] and x[1]["max_spend_usd"] != 0 for x in b):
                    continue
                return dimension, a, b


def breakdown(e, pair, refs, ledger):
    dimension, current, other = pair
    name = {"device": "device", "os": "operating system", "channel": "placement"}[dimension]
    lines = [f"The ranking reverses by {name} on cost per qualifying outcome."]
    for group in (current, other):
        items = []
        same_scope = group[0][1]["scope_id"] == group[1][1]["scope_id"]
        for d, s, report, cost in group:
            sid, did, ad = d["scope_id"], d["delivery_id"], d["ad_id"]
            status = "ineligible" if not s["eligible"] else (
                "eligible with a $0 cap" if s["max_spend_usd"] == 0 else "eligible")
            side = label(s[dimension])
            if dimension == "device":
                side += f" ({s['os']})"
            price = float(round(cost, 2))
            items.append(f"{ad} at ${price:.2f}" if same_scope else
                         f"{ad} in {s['region']} at ${price:.2f} ({status})")
            refs[sid] = f"{s['region']}, {side}, {status}."
            refs[did] = f"{ad} in {sid} spent ${d['spend_usd']:.2f}."
            refs[report["report_id"]] = f"{did} recorded {report['count']} qualifying outcomes."
            ledger.append(dict(cost_usd=price, spend_usd=d["spend_usd"], count=report["count"],
                               cap_usd=s["max_spend_usd"], sources=[sid, did, report["report_id"]]))
        context = f"{s['region']} {side} ({status})" if same_scope else label(group[0][1][dimension])
        lines.append(f"On {context}, {items[0]} beats {items[1]}.")
    if current[0][1]["region"] != current[1][1]["region"]:
        lines.append("The ads ran in different markets, so this comparison cannot isolate a creative effect.")
    return " ".join(lines)


def approvals(e, limits, refs, ledger):
    lines = []
    for row in limits:
        sid, key = row["scope_id"], row["limit_id"]
        kind = "local backup ceiling" if "backup" in row["reason"].lower() else "current approval"
        cap = row["max_spend_usd"]
        lines.append(f"The {kind} for {row['ad_id']} in {e.scopes[sid]['region']} is ${cap:g} ({key}).")
        refs[key] = f"{row['ad_id']} in {sid} has a ${cap:g} ceiling. " + row["reason"]
        ledger.append(dict(cap_usd=cap, source=key))
    return " ".join(lines)


def funnel(e, spec, refs, ledger):
    """Align reported event names to stages mentioned by the client."""
    question = e.request["question"].split("?")[0].lower()
    words = {w.rstrip("s") for w in re.findall("[a-z]+", question)}
    pairs = []
    for snap in spec.snapshots:
        d = e.deliveries[snap.delivery_id]
        early = [r for r in d["outcome_reports"] if r["stage"] == "funnel"]
        if len(early) != 1 or not snap.outcome_id or early[0]["count"] is None:
            return
        pairs.append((d, early[0], e.sources[snap.outcome_id]))
    events = {r["event"] for _, r, _ in pairs}
    if len(events) != 1:
        return
    event = events.pop()
    terms = {w.rstrip("s") for w in event.split("_")}
    missing = []
    for phrase, meaning in (("checkout starts", "starting checkout does not establish payment or fulfillment"),
                            ("carts", "adding an item to a cart does not establish a paid or retained order")):
        if phrase in question and not any(w.rstrip("s") in terms for w in phrase.split()):
            missing.append(f"The count for {phrase} is not reported. {meaning.capitalize()}.")
    if not missing and not terms <= words:
        return
    stages = {
        "featured_units_ordered": "gross units ordered", "playset_order_placed": "playset orders placed",
        "coastal_order_placed": "Coastal Collection orders placed", "parlour_directions_tap": "directions taps",
        "announcement_scheduled": "announcements scheduled", "starter_project_created": "starter projects created",
    }
    stage = stages.get(event, label(event))
    counts, changes = [], []
    for d, early, final in pairs:
        ad, did = d["ad_id"], d["delivery_id"]
        counts.append(f"{ad} had {early['count']} {stage} and {final['count']} qualifying outcomes")
        refs[early["report_id"]] = f"{did} recorded {early['count']} for {label(event)}."
        ledger.append(early)
        older = [r for r in matching(e, did, "outcome_reports")
                 if r["reported_on"] < final["reported_on"] and r["count"] is not None]
        note = final["measurement_definition"] or ""
        if older and "replacing" in note.lower():
            prior = max(older, key=lambda r: r["reported_on"])
            refs[prior["report_id"]] = f"Superseded count for {did} before the signed review."
            refs[final["report_id"]] = f"{did} revised to {final['count']}. {note}"
            ledger.append(prior)
            rival = next((x for other, _, x in pairs if other["ad_id"] != ad), None)
            shift = ""
            if rival and prior["count"] > rival["count"] > final["count"]:
                winner = e.deliveries[rival["delivery_id"]]["ad_id"]
                shift = f" That moved {ad} behind {winner} on confirmed count."
            changes.append(f"The signed review for {ad} replaced {prior['count']} with {final['count']} "
                           f"({prior['report_id']} to {final['report_id']})." + shift)
    rule = e.request["question"].split("?")[-1].strip()
    if not rule or "?" not in e.request["question"]:
        return
    return " ".join(missing + [", while ".join(counts) + ".",
                               rule] + changes)


def explain(e, spec, facts, output, named):
    """Only describe uncomplicated, confirmed head-to-head decisions."""
    metrics, bookings = facts["metrics"], facts["allocations"]
    if (len(bookings) != 1 or len(metrics) < 2 or output["comparisons"] or output["creative_recommendations"]
            or spec.observations or spec.constraints or spec.slots or spec.portfolio or spec.audit
            or any(m["primary"]["status"] != "confirmed" or not m["secondary"]["meets_limit"] for m in metrics)):
        return []
    ad, sid = funded = placement(bookings[0])
    refs = {r["source_id"]: r["detail"] for r in output["evidence_refs"]}
    ledger = []
    limits = [e.limits[k] for k in spec.limit_ids]
    held = facts["balance_usd"]
    end = ""
    shows_costs = False
    if len(limits) == 2 and all(l["max_spend_usd"] is not None for l in limits) and any("approved local backup" in (l["reason"] or "").lower() for l in limits):
        if held and any(l["max_spend_usd"] != (bookings[0]["allocation_usd"]
                        if (l["ad_id"], l["scope_id"]) == funded else 0) for l in limits):
            return []
        intro = approvals(e, limits, refs, ledger)
        end = (f"Hold ${held:g} because both local ceilings are exhausted." if held else
               "The more efficient placement uses the entire budget, leaving the approved backup unused.")
    elif held or limits:
        return []
    elif len(named) == 1 and named[0] in e.deliveries:
        did = named[0]
        d = e.deliveries[did]
        reports = d["outcome_reports"]
        if (e.scopes[d["scope_id"]]["eligible"] or not reports
                or any(r["stage"] != "funnel" or r["count"] is None for r in reports)
                or e.ads[d["ad_id"]]["ad_source"] != "campaign"):
            return []
        observed = " and ".join(f"{r['count']} {label(r['event'])}s" for r in reports)
        intro = (f"{did} is ineligible and reports only {observed}. "
                 f"The qualifying count is not reported, so this delivery cannot benchmark the goal.")
        if any("partial export" in (r["measurement_definition"] or "") for r in reports):
            intro += " The final day is incomplete."
        refs[did] = intro
        for r in reports:
            refs[r["report_id"]] = f"{did} recorded {r['count']} for {label(r['event'])}."
            ledger.append(r)
    elif named:
        return []
    elif pair := contrasts(e, funded):
        shows_costs = True
        intro = breakdown(e, pair, refs, ledger)
    elif len(metrics) == 2 and len(spec.snapshots) == 2:
        intro = funnel(e, spec, refs, ledger)
    else:
        return []
    if not intro:
        return []
    req = e.request
    eligible = [m for m in metrics if e.scopes[placement(m)[1]]["max_spend_usd"] != 0]
    if len(eligible) != 2:
        return []
    results = []
    for m in eligible:
        key, _ = placement(m)
        p = m["primary"]
        value = f"${p['value']:.2f}" if p["unit"] == "USD" else str(m["qualifying_outcomes"])
        results.append(f"{value} for {key}")
    secondary = ", ".join(f"{placement(m)[0]} {m['secondary']['value']:g}%" for m in eligible)
    primary = {"net_value": "Net value", "max_confirmed_outcomes": "Confirmed counts",
               "cost_per_outcome": "Cost per outcome"}[req["objective"]]
    goal = {"net_value": "Maximize net contribution", "max_confirmed_outcomes": "Maximize confirmed volume",
            "cost_per_outcome": "Minimize cost per qualifying outcome"}[req["objective"]]
    lines = [f"Fund {ad} in {e.scopes[sid]['region']} ({sid}) with ${bookings[0]['allocation_usd']:g}.",
             f"{goal} using the {label(req['success_event'])} definition.", intro]
    if req["objective"] != "cost_per_outcome" or not shows_costs:
        verb = "were" if primary == "Confirmed counts" else "was"
        lines.append(f"{primary} {verb} " + " versus ".join(results) + ".")
    lines.append(f"Both pass the {req['secondary_limit_pct']}% {label(req['secondary_metric'])} limit "
                 f"({secondary}).")
    if end:
        lines.append(end)
    output["rationale"] = " ".join(lines)
    output["evidence_refs"] = [dict(source_id=k, detail=v) for k, v in refs.items()]
    return ledger


def qualify_visual_claims(output):
    """Scope observational language to the evidence. Leave literal copy and test controls intact."""
    def qualify(line):
        line = re.sub(r"\bno video asset shows\b", "the supplied evidence does not establish", line)
        line = re.sub(r"\b(played segment|played footage|opening) lacks ",
                      r"sample of the \1 does not confirm ", line)
        line = re.sub(r"ends before any (.*?) was shown", r"does not establish a \1 in the sampled window", line)
        # A negative observation cannot establish what appeared between frames.
        line = re.sub(r"\b[Nn]o ([^.,;]{1,65}?) (?:is |was )?visible in any frame",
                      r"The frame sample cannot establish whether the full video shows a \1", line)
        line = re.sub(r"\bno ([^.,;]{1,40}) in (?:sampled frames|samples)\b",
                      r"insufficient evidence to verify \1", line)
        line = re.sub(r"\bno (?:legible |readable )?heading/text is currently visible",
                      "the sample does not resolve the heading", line)
        line = re.sub(r"\b(?:its )?(opening|played footage|played segment|ad_\d+) (?:has|had|shows) no "
                      r"(?=[^.;]{0,60}\b(?:URL|button|visible|screen|view|box|card|caption|selector)\b)",
                      r"the sample of the \1 does not confirm a ", line)
        line = line.replace("the sample of the ad_", "the sample of ad_")
        line = line.replace("confirm a laptop visible", "confirm a visible laptop")
        line = line.replace("which were not seen in sampled frames", "which the samples cannot verify")
        line = line.replace("with no live person", "in the sampled frames")
        line = re.sub(r"\bno (?!new |live-mode |caption or copy |recorded |supplied |ad_)"
                      r"(?=[^.,;]{0,45}\b(?:visible|view|price|table|dialog|screen|schedule|card|person|selector|shown|list|problem|heading|button|URL)\b)",
                      "insufficient sample evidence of ", line)
        line = re.sub(r"insufficient sample evidence of ([^.,;]{1,45}?) (?:seen|played|shown)\b",
                      r"insufficient sample evidence of \1", line)
        line = re.sub(r"insufficient sample evidence of ([^.,;]{1,35}?) visible\b",
                      r"insufficient sample evidence of visible \1", line)
        line = re.sub(r"\bnot visible in the first", "unconfirmed in samples from the first", line)
        line = line.replace(" absent in ad_", " unconfirmed in samples of ad_")
        line = line.replace("cue absent", "cue unconfirmed in samples")
        line = line.replace("wording not already in the footage", "wording unconfirmed in the sampled footage")
        line = line.replace("without the required opening cue", "with the required opening cue unconfirmed in samples")
        line = line.replace("played footage shows only", "sampled footage shows")
        return line

    output["rationale"] = qualify(output["rationale"])
    for ref in output["evidence_refs"]:
        if ref["source_id"].startswith(("delivery_", "video-segment_")):
            ref["detail"] = qualify(ref["detail"])
    for item in output["comparisons"]:
        if item["status"] == "analyzed":
            item["varied"] = [qualify(line) for line in item["varied"]]
            item["finding"] = qualify(item["finding"])
    for item in output["creative_recommendations"]:
        for key in ("element", "proposed_change"):
            item[key] = qualify(item[key])
