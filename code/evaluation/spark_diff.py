"""Compare two generated CSVs and their writer traces before promoting a rewrite."""
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import median

from evaluate import final_writer
from evidence import read_csv
from providers import META, SPARK, WORK


def lengths(rows):
    sizes = sorted(len(r["rationale"]) for r in rows)
    bins = [sum(a <= n < b for n in sizes) for a, b in
            [(0, 150), (150, 200), (200, 250), (250, 301), (301, float("inf"))]]
    return " | ".join(map(str, [min(sizes), median(sizes), max(sizes), *bins]))


def compare(previous, current):
    old, new = [read_csv(d / "output.csv") for d in (previous, current)]
    assert len(old) == len(new) == 500
    changes, authors, attempts = Counter(), Counter(), Counter()
    rows = []
    for before, after in zip(old, new, strict=True):
        key = before["case_id"]
        changed = [k for k, v in before.items() if v != after[k]]
        assert set(changed) <= {"rationale"}, (key, changed)
        changes.update(changed)
        path = Path("writer") / (key + ".json")
        original = json.loads((previous / "traces" / path).read_text())
        writer = original["calls"][-1]["model"]
        trace = json.loads((current / path).read_text())
        final = final_writer(current, key)
        authors[final] += 1
        if writer == META:
            assert not changed and final == META and not trace.get("spark_pass")
            continue
        assert trace["spark_pass"]
        calls = trace["calls"][trace["brief_start"]:]
        assert all(c["model"] == SPARK for c in calls) and any("raw" in c for c in calls)
        assert final == SPARK or trace.get("retained_ember")
        attempts[len(trace["brief_errors"])] += 1
        rows.append((key, writer, final, before["rationale"], after["rationale"]))
    assert len(rows) == 362
    lines = [
        "# Final rationale comparison", "",
        f"Previous CSV SHA-256 `{sha256((previous / 'output.csv').read_bytes()).hexdigest()}`.",
        f"Current CSV SHA-256 `{sha256((current / 'output.csv').read_bytes()).hexdigest()}`.", "",
        f"Spark processed 362 previous Gemini rows. {changes['rationale']} rationales changed. "
        "All 138 original Ember rows stayed identical. Every other CSV field matched in all 500 rows, "
        "including the exact evidence JSON with citation order and details.", "",
        f"Final writers were {authors[SPARK]} Spark and {authors[META]} Ember. "
        f"Spark acceptances by repair count were {attempts[0]} first replies, {attempts[1]} after one, "
        f"{attempts[2]} after two and {attempts[3]} after three. Retained earlier Ember drafts numbered {attempts[4]}.", "",
        "## Rationale length in characters", "",
        "| Set | Minimum | Median | Maximum | Below 150 | 150–199 | 200–249 | 250–300 | Over 300 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        f"| Previous 500 | {lengths(old)} |", f"| Current 500 | {lengths(new)} |",
        f"| Rewrite set | {lengths([dict(rationale=r[-1]) for r in rows])} |", "",
        "## All 362 rewrite targets", "",
        "| Case | Earlier writer | Final writer | Earlier rationale | Final rationale |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(x.replace("|", r"\|").replace("\n", " ") for x in row) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    report = compare(WORK / "pre-spark-writer", WORK / "rewrite")
    (WORK.parent / "docs/spark-diff.md").write_text(report, encoding="utf-8")
    print(report.split("## All")[0])
