"""One-time migration from a replay bundle containing Gemini short rationales."""
import json
from functools import partial

from evidence import requests
from main import plan, run
from planner import Planner
from providers import Client, PRODUCTION, REPLAY, SPARK, WORK
from writer import Writer


def rewrite():
    client = Client(PRODUCTION, offline=True)
    client.load_replay()
    for path in (REPLAY / "traces/writer").glob("*.json"):
        trace = json.loads(path.read_text())
        if trace["calls"][-1]["model"].startswith("gemini-"):
            client.spark_cases.add(path.stem)
    client.spark_client = Client([SPARK])
    folder = WORK / "rewrite"
    folder.mkdir(exist_ok=True)
    builder = Planner(client, folder / "planner")
    writer = Writer(client, folder / "writer")
    print(f"Spark cases: {len(client.spark_cases)}", flush=True)
    failures = run(requests(), folder / "output.csv", partial(plan, builder=builder, writer=writer),
                   workers=8, traces=folder)
    if failures or builder.fallbacks or writer.fallbacks:
        raise SystemExit(f"Incomplete generation: {failures}, {builder.fallbacks}, {writer.fallbacks}")
    print("Generation complete")


if __name__ == "__main__":
    rewrite()
