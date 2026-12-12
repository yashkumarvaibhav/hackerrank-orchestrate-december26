"""Read-only, cutoff-scoped evidence. No report version is chosen here."""
import csv
import re
import sqlite3
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE if (HERE / "dataset").is_dir() else HERE.parent
DATA = ROOT / "dataset"


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def requests(samples=False):
    return read_csv(DATA / ("sample_marketing_requests.csv" if samples else "marketing_requests.csv"))


@dataclass
class Evidence:
    request: dict
    brief: str
    scopes: dict
    ads: dict
    deliveries: dict
    limits: dict
    arms: dict
    sources: dict

    def reports(self, delivery_id, kind):
        return self.deliveries[delivery_id][kind]


class Catalog:
    """Index immutable kickoff records once. Each packet has its own visibility boundary."""

    def __init__(self, root=DATA):
        root = root.resolve()
        self.root = root
        self.briefs = {}
        for path in (root / "campaign_briefs").glob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.briefs[re.search(r'campaign_\d+', text)[0]] = text
        self.tables = {}
        for name, key in [
            ("case_scopes", "case_id"), ("delivery_report", "scope_id"),
            ("ads", "campaign_id"), ("ad_limits", "scope_id"),
            ("outcome_reports", "delivery_id"), ("secondary_reports", "delivery_id"),
            ("ab_tests", "delivery_id"), ("video_segment_metrics", "delivery_id"),
        ]:
            index = defaultdict(list)
            db = sqlite3.connect((root / f"{name}.sqlite").as_uri() + "?mode=ro", uri=True)
            try:
                db.row_factory = sqlite3.Row
                for row in db.execute(f"SELECT * FROM {name}"):
                    index[row[key]].append(dict(row))
            finally:
                db.close()
            self.tables[name] = index

    def packet(self, request):
        cutoff = date.fromisoformat(request["as_of"]).isoformat()
        cid, campaign = request["case_id"], request["campaign_id"]

        def visible(table, key):
            for row in self.tables[table].get(key, ()):
                if all(row.get(field, "") <= cutoff for field in
                       ("delivery_date", "reported_on", "effective_on")):
                    yield row

        ads = {a["ad_id"]: dict(a, media_paths=a["media_path"].splitlines())
               for a in visible("ads", campaign)}
        scopes, deliveries, limits = {}, {}, {}
        arms = defaultdict(lambda: defaultdict(list))
        sources = {cid: request, campaign: self.briefs[campaign], **ads}
        # Peer scopes are detached. Only admit peers linked to this client.
        local = {s["scope_id"]: s for s in visible("case_scopes", cid)}
        for scope in [*local.values(), *visible("case_scopes", None)]:
            sid = scope["scope_id"]
            rows = [d for d in visible("delivery_report", sid) if d["ad_id"] in ads]
            if sid not in local:
                rows = [d for d in rows if ads[d["ad_id"]]["ad_source"] == "peer"]
                if not rows:
                    continue
            scopes[sid] = scope
            for limit in visible("ad_limits", sid):
                if limit["ad_id"] in ads:
                    limits[limit["limit_id"]] = limit
            for row in rows:
                did = row["delivery_id"]
                delivery = deliveries[did] = row.copy()
                for table in ("outcome_reports", "secondary_reports", "video_segment_metrics"):
                    reports = delivery[table] = list(visible(table, did))
                    for report in reports:
                        sources[report.get("report_id") or report["segment_report_id"]] = report
                for arm in visible("ab_tests", did):
                    arms[arm["comparison_id"]][arm["arm_id"]].append(arm)
        sources.update(scopes)
        sources.update(deliveries)
        sources.update(limits)
        sources.update(arms)
        return Evidence(request, self.briefs[campaign], scopes, ads, deliveries,
                        limits, dict(arms), sources)
