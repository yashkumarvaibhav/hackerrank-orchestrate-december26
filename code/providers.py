"""OpenAI-compatible transport. Credentials never enter request bodies or diagnostics."""
import hashlib
from http.client import HTTPException
import json
import os
import threading
import time
from pathlib import Path
from urllib import request, error

from evidence import ROOT

WORK = Path(__file__).resolve().parent / ".planner"
REPLAY = WORK.parent / "replay"
META = "muse-ember-1.1"
SPARK = "muse-spark-1.3-contributor"
GEMINI = "gemini-3.5-flash-lite"
GOOGLE = ("https://generativelanguage.googleapis.com/v1beta/openai", "GEMINI_API_KEY")
MODELS = {
    META: ("https://api.meta.ai/v1", "META_MODEL_API_KEY"),
    SPARK: ("https://api.meta.ai/v1", "META_MODEL_API_KEY"),
    GEMINI: GOOGLE,
    "gemini-3.1-flash-lite": GOOGLE,
    "openai/gpt-oss-120b": ("https://api.groq.com/openai/v1", "GROQ_API_KEY"),
}


PRODUCTION = (META, GEMINI, "gemini-3.1-flash-lite", "openai/gpt-oss-120b")


TRACES = WORK / "runs" / ",".join(PRODUCTION).replace("/", "_")


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.{threading.get_ident()}.tmp")
    tmp.write_text(compact(obj), encoding="utf-8")
    tmp.replace(path)


def credentials():
    path = ROOT / ".env"
    names = {v[1] for v in MODELS.values()}
    keys = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            k, _, v = line.strip().removeprefix("export ").partition("=")
            if k.strip() in names:
                keys[k.strip()] = v.split(" #")[0].strip().strip("\"'")
    return {k: os.environ.get(k, keys.get(k, "")) for k in names}


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def post(url, key, body):
    req = request.Request(url + "/chat/completions", compact(body).encode(),
                          {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with request.build_opener(NoRedirect).open(req, timeout=120) as response:
        data = json.load(response)
    raw = data["choices"][0]["message"]["content"]
    if not isinstance(raw, str):
        raise ValueError("Missing content")
    return raw, data.get("usage") or {}


def request_body(model, messages, schema, structured):
    body = dict(model=model, messages=messages, temperature=0,
                response_format={"type": "json_object"})
    if structured:
        body["response_format"] = {
            "type": "json_schema", "json_schema": {"name": "verdict", "schema": schema}
        }
    digest = hashlib.sha256(compact([body, schema]).encode()).hexdigest()
    return body, digest


class Client:
    def __init__(self, models, cache=WORK / "cache", offline=False):
        if not models or any(m not in MODELS for m in models):
            raise ValueError("Unsupported model chain")
        self.models = list(models)
        self.cache = cache
        self.responses = None
        self.spark_cases = set()
        self.spark_client = None
        self.keys = {} if offline else credentials()
        self.lock = threading.Lock()
        self.next_at = {}
        self.daily_exhausted = set()

    def load_replay(self):
        """Index only recorded model responses by original request hash. Never replay plans."""
        self.responses = {}
        for stage in ("planner", "writer"):
            for path in (REPLAY / "traces" / stage).glob("*.json"):
                trace = json.loads(path.read_text(encoding="utf-8"))
                if stage == "writer" and trace.get("spark_pass"):
                    self.spark_cases.add(path.stem)
                for call in trace["calls"]:
                    if "raw" in call:
                        self.responses[call["cache_key"]] = {k: call[k] for k in ("raw", "usage")}

        if self.spark_cases:
            self.spark_client = Client([SPARK], offline=True)
            self.spark_client.responses = self.responses

    def pace(self, model):
        with self.lock:
            now = time.monotonic()
            start = max(now, self.next_at.get(model, now))
            self.next_at[model] = start + (0.43 if model in (META, SPARK) else 4.2)
        time.sleep(start - now)

    def complete(self, messages, schema, calls, *, only=None, structured=False):
        if only is not None and only not in self.models:
            raise ValueError("Model outside configured chain")
        for model in self.models if only is None else [only]:
            url, name = MODELS[model]
            body, digest = request_body(model, messages, schema, structured)
            path = self.cache / (digest + ".json")
            info = dict(model=model, cache_key=digest)
            if self.responses is not None:
                result = self.responses.get(digest)
                if result is None:
                    if only or model == self.models[-1]:
                        calls.append(dict(**info, error="missing recorded response"))
                    continue
                calls.append(dict(**info, cached=True, **result))
                return result["raw"]
            if path.exists():
                result = json.loads(path.read_text(encoding="utf-8"))
                calls.append(dict(**info, cached=True, **result))
                return result["raw"]
            if model in self.daily_exhausted:
                continue
            key = self.keys.get(name)
            if not key:
                if self.keys or only or model == self.models[-1]:
                    calls.append(dict(**info, error="cache miss without credentials"))
                continue
            for attempt in range(6 if model == SPARK or (structured and model == META) else 2):
                self.pace(model)
                if model in self.daily_exhausted:
                    break
                start = time.monotonic()
                info["started_at"] = time.time()
                retry = 0
                try:
                    raw, usage = post(url, key, body)
                    for secret in self.keys.values():
                        if secret:
                            raw = raw.replace(secret, "[redacted]")
                    usage = {k: usage[k] for k in ("prompt_tokens", "completion_tokens", "total_tokens")
                             if type(usage.get(k)) is int}
                    result = dict(raw=raw, usage=usage)
                    save(path, result)
                    calls.append(dict(**info, cached=False, seconds=time.monotonic()-start, **result))
                    return raw
                except error.HTTPError as exc:
                    reason = f"HTTP {exc.code}"
                    transient = exc.code in (408, 429) or exc.code >= 500
                    delay = exc.headers.get("Retry-After", "") if exc.headers else ""
                    retry = int(delay) if delay.isdigit() else 0
                    if structured and exc.code == 429:
                        # Inspect only the quota metric. Never persist the response body.
                        quota = exc.read(32768).lower().replace(b"_", b"").replace(b" ", b"")
                        if b"perday" in quota or b"daily" in quota:
                            self.daily_exhausted.add(model)
                            reason, transient = "HTTP 429 daily quota", False
                    exc.close()
                except (OSError, HTTPException, ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
                    reason, transient = type(exc).__name__, True
                calls.append(dict(**info, cached=False, error=reason, seconds=time.monotonic()-start))
                if not transient:
                    break
                delay = max(2 ** attempt, min(retry, 60))
                if reason == "HTTP 429":
                    delay = max(delay, 15)
                with self.lock:
                    self.next_at[model] = max(self.next_at.get(model, 0), time.monotonic()+delay)
                time.sleep(delay)
        return None
