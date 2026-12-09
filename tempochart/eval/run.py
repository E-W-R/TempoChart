"""Query the evaluation models and cache every response.

    # synchronous (Gemma): ~10 concurrent requests, retry with backoff
    python -m tempochart.eval.run sync  --model gemma-4-31b --test-sets latest post_cutoff pre_cutoff
    # OpenRouter Batch API (Luna): submit, poll, collect; images must be public URLs
    python -m tempochart.eval.run batch --model gpt-5.6-luna-batch --image-base-url https://raw.githubusercontent.com/<owner>/<repo>/<sha>
    # what is cached so far, and what it cost
    python -m tempochart.eval.run status

Inputs: build/eval/<test_set>/questions.jsonl (tempochart.build). One question per call, same prompt for
both models: the 640x480 PNG, the question text, the unit hint and a format line for the answer type, with the
final answer in <answer> tags. No tools, no web plugin, no :online ids.

Cache: results/<model>/<test_set>/<qid>.json, one file per answered question (written atomically). A rerun
skips every cached question, so it costs nothing. A response that hits the token limit or has no <answer> tag
is cached (it is scored wrong and counted as a parse failure); transport/provider errors are not cached and are
retried on the next run.

Subsets: --qids answers only the named questions, and --results-dir caches them under another directory (its
spend, not results/'s, counts towards --budget), e.g. for a few questions asked of extra models:

    python -m tempochart.eval.run sync --model muse-spark-1.2 --test-sets latest --qids 14100036_2_q02 ... \
        --results-dir results_extra --budget 2

Safety: the run stops if the total cost of all cached responses (every model) reaches --budget, on HTTP 402
(credit or key limit), or if a response shows web use (URL citations) or costs far more than its tokens.
"""

from __future__ import annotations

import argparse
import base64
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import random
import re
import sys
import threading
import time
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

from tempochart.config import ROOT, load_config, path
from tempochart.tables import write_json_atomic

API = "https://openrouter.ai/api/v1"
RESULTS = ROOT / "results"
QIDS: set[str] | None = None  # --qids: answer only these questions

# US$ per token (input, output) as listed on OpenRouter on 2026-12-02; used for the cost sanity check
# and when a batch row reports no cost.
PRICES = {
    "gpt-5.6-luna-batch": (0.10e-6, 0.60e-6),
    "gemma-4-31b": (0.10e-6, 0.34e-6),
    "muse-spark-1.2-contributor": (0.10e-6, 0.20e-6),  # listed 2026-12-07; web search $0.0025/request if used
    "muse-glimmer-30b-batch": (0.24e-6, 0.96e-6),      # batch prices, listed 2026-12-07
    "gemini-3.8-flash-batch": (0.375e-6, 1.875e-6),    # batch prices, listed 2026-12-07 (images billed as input)
    "muse-spark-1.2": (1.25e-6, 4.25e-6),               # listed 2026-12-09
    "gpt-6-astra-batch": (5e-6, 25e-6),                 # batch prices, listed 2026-12-09
    "gpt-6-astra": (10e-6, 50e-6),                      # standard OpenAI endpoint, listed 2026-12-09
    "claude-opus-5.5": (4e-6, 20e-6),                   # Anthropic endpoint, listed 2026-12-09
    "qwen3.8-max": (2e-6, 6e-6),                        # qwen3.8-max-0902 on Alibaba, listed 2026-12-09
    "gemini-3.5-flash": (1.5e-6, 9e-6),                 # Google AI Studio standard tier, listed 2026-12-09
    "kimi-k3": (3e-6, 15e-6),                           # Moonshot AI endpoint, listed 2026-12-09
}

INSTRUCTION = "Answer the question about the chart image. Read values from the chart as carefully as you can."
FORMAT = {
    "numeric": "Give a number only, in the unit stated, with no unit words, symbols or thousands separators.",
    "multiple_choice": "Give the letter of the correct option only.",
    "binary_yes_no": "Answer Yes or No.",
    "binary_true_false": "Answer True or False.",
    "categorical": "Give the label exactly as it appears on the chart; for a time period, write it exactly as it is written on the chart's axis.",
    "either_or": "Answer with one of the two options in the question, word for word.",
}


class Stop(Exception):
    """Abort the whole run (budget, 402, suspected web use)."""


# ----------------------------------------------------------------------------- inputs and prompt


def eval_dir() -> Path:
    return path("qa_build").parent / "eval"


def load_questions(ts: str) -> list[dict]:
    p = eval_dir() / ts / "questions.jsonl"
    qs = [json.loads(line) for line in p.read_text().splitlines() if line.strip()]
    return [q for q in qs if q["qid"] in QIDS] if QIDS else qs


def format_line(q: dict) -> str:
    at = q["answer_type"]
    if at == "binary":
        return FORMAT["binary_true_false" if re.search(r"\btrue or false\b", q["text"], re.I) else "binary_yes_no"]
    if at == "categorical" and q["question_type"] == "either_or":
        return FORMAT["either_or"]
    return FORMAT[at]


def prompt_text(q: dict) -> str:
    text = q["text"]
    if q.get("unit"):
        text += f"\n(Answer in {q['unit']}.)"
    return f"{INSTRUCTION} {format_line(q)} Put your final answer inside <answer></answer> tags.\n\nQuestion: {text}"


def model_cfg(key: str) -> dict:
    m = load_config()["eval_models"][key]
    extra = {"reasoning": m["reasoning"]} if m.get("reasoning") else {}
    if m.get("provider_routing"):  # OpenRouter provider routing for the sync route, e.g. {only: [openai]}
        extra["provider"] = m["provider_routing"]
    return {"id": m["model"], "max_tokens": int(m["max_tokens"]), "extra": extra, "batch_providers": m.get("batch_providers")}


def request_body(q: dict, mcfg: dict, image_url: str, model: str | None) -> dict:
    body = {
        "messages": [{"role": "user", "content": [
            {"type": "image_url", "image_url": {"url": image_url}},
            {"type": "text", "text": prompt_text(q)},
        ]}],
        "max_tokens": mcfg["max_tokens"],
        "usage": {"include": True},
        **mcfg["extra"],
    }
    if model:
        body = {"model": model, **body}
    return body


def extract_answer(content: str) -> str | None:
    found = re.findall(r"<answer>(.*?)</answer>", content or "", re.S | re.I)
    return found[-1].strip() if found else None


# ----------------------------------------------------------------------------- cache, cost, safety


def cache_path(model: str, ts: str, qid: str) -> Path:
    return RESULTS / model / ts / f"{qid}.json"


def total_cost() -> float:
    tot = 0.0
    for p in RESULTS.glob("*/*/*.json"):
        try:
            tot += float(json.loads(p.read_text()).get("cost") or 0)
        except (ValueError, OSError):
            pass
    return tot


class Budget:
    def __init__(self, limit: float):
        self.limit = limit
        self.lock = threading.Lock()
        self.spent = total_cost()

    def add(self, cost: float) -> None:
        with self.lock:
            self.spent += cost

    def check(self) -> None:
        if self.spent >= self.limit:
            raise Stop(f"budget reached: ${self.spent:.2f} of ${self.limit:.2f} spent (all cached responses)")


def safety_check(model: str, resp: dict, cost: float | None) -> list[str]:
    """Signs of web use or tools: URL citations, tool calls, or a cost far above the token price."""
    problems = []
    msg = (resp.get("choices") or [{}])[0].get("message") or {}
    if msg.get("annotations"):
        problems.append(f"response has annotations (web citations?): {str(msg['annotations'])[:200]}")
    if msg.get("tool_calls"):
        problems.append("response contains tool calls")
    u = resp.get("usage") or {}
    pin, pout = PRICES[model]
    expected = (u.get("prompt_tokens") or 0) * pin + (u.get("completion_tokens") or 0) * pout
    web = {k: v for k, v in {**u, **(u.get("server_tool_use") or {})}.items() if "web_search" in k and v}
    if web:
        problems.append(f"usage reports web search: {web}")
    if cost is not None and cost > 2.5 * expected + 0.001:
        problems.append(f"cost ${cost:.5f} is far above the token price (${expected:.5f}): web search fee?")
    return problems


def record(model: str, mcfg: dict, q: dict, resp: dict, body: dict, image_url_desc: str, seconds: float | None,
           route: str, cost: float | None, cost_source: str, extra: dict | None = None) -> dict:
    choice = (resp.get("choices") or [{}])[0]
    msg = choice.get("message") or {}
    content = msg.get("content") or ""
    u = resp.get("usage") or {}
    answer = extract_answer(content)
    finish = choice.get("finish_reason") or choice.get("native_finish_reason")
    req = json.loads(json.dumps(body))
    req["messages"][0]["content"][0]["image_url"]["url"] = image_url_desc  # never store image bytes
    return {
        "model_key": model, "model": mcfg["id"], "route": route,
        "qid": q["qid"], "test_set": q["test_set"], "chart_id": q["chart_id"],
        "answer_type": q["answer_type"], "question_type": q["question_type"],
        "image": q["image"], "image_sha256": q["image_sha256"],
        "prompt": prompt_text(q), "request": req,
        "provider": resp.get("provider"), "response_model": resp.get("model"), "response_id": resp.get("id"),
        "finish_reason": finish, "native_finish_reason": choice.get("native_finish_reason"),
        "content": content, "reasoning": msg.get("reasoning"),
        "answer": answer,
        "parse_failure": answer is None,
        "hit_token_limit": finish == "length",
        "prompt_tokens": u.get("prompt_tokens"), "completion_tokens": u.get("completion_tokens"),
        "reasoning_tokens": (u.get("completion_tokens_details") or {}).get("reasoning_tokens"),
        "cost": cost, "cost_source": cost_source,
        "seconds": seconds,
        "sampling": {k: body.get(k) for k in ("temperature", "top_p", "seed")} | {"note": "provider defaults (not sent)"},
        "no_tools": True, "web_access": False,
        "answered_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "usage": u,
        **(extra or {}),
    }


# ----------------------------------------------------------------------------- synchronous route


def run_sync(model: str, test_sets: list[str], concurrency: int, budget: Budget, limit: int | None, key: str) -> int:
    mcfg = model_cfg(model)
    session = requests.Session()
    headers = {"Authorization": f"Bearer {key}", "X-Title": "TempoChart eval"}
    stop = threading.Event()
    stop_reason: list[str] = []
    lock = threading.Lock()
    stats = {"done": 0, "errors": 0, "parse_fail": 0}

    def one(q: dict) -> None:
        if stop.is_set():
            return
        img = base64.b64encode((ROOT / q["image"]).read_bytes()).decode()
        body = request_body(q, mcfg, f"data:image/png;base64,{img}", mcfg["id"])
        delay = 5.0
        for attempt in range(1, 9):
            if stop.is_set():
                return
            try:
                budget.check()
                t0 = time.time()
                r = session.post(f"{API}/chat/completions", headers=headers, json=body, timeout=900)
                secs = round(time.time() - t0, 1)
                if r.status_code == 402 and "in_flight" in r.text:
                    # credit held back by open requests/batches: temporary, wait and retry
                    raise RuntimeError(f"HTTP 402 in-flight budget (temporary): {r.text[:200]}")
                if r.status_code == 402:
                    raise Stop(f"HTTP 402 from OpenRouter (credit or key limit): {r.text[:300]}")
                d = r.json() if r.content else {}
                err = d.get("error") or (d.get("choices") or [{}])[0].get("error")
                if r.status_code != 200 or err:
                    raise RuntimeError(f"HTTP {r.status_code}: {str(err or r.text)[:300]}")
                msg = (d.get("choices") or [{}])[0].get("message") or {}
                fin = (d.get("choices") or [{}])[0].get("finish_reason")
                if not (msg.get("content") or "").strip() and fin != "length" and attempt < 3:
                    raise RuntimeError(f"empty content (finish_reason={fin})")
                cost = (d.get("usage") or {}).get("cost")
                problems = safety_check(model, d, cost)
                if problems:
                    raise Stop(f"{q['test_set']}/{q['qid']}: " + "; ".join(problems))
                rec = record(model, mcfg, q, d, body, f"file:{q['image']}", secs, "sync", cost, "usage.cost",
                             {"attempts": attempt})
                write_json_atomic(cache_path(model, q["test_set"], q["qid"]), rec)
                budget.add(float(cost or 0))
                with lock:
                    stats["done"] += 1
                    stats["parse_fail"] += rec["parse_failure"]
                    n = stats["done"]
                if n % 25 == 0:
                    print(f"  {model}: {n} answered, {stats['parse_fail']} parse failures, {stats['errors']} retried errors, "
                          f"total spend ${budget.spent:.3f}", flush=True)
                return
            except Stop as e:
                with lock:
                    if not stop.is_set():
                        stop_reason.append(str(e))
                    stop.set()
                return
            except (requests.RequestException, RuntimeError, ValueError) as e:
                with lock:
                    stats["errors"] += 1
                print(f"  retry {attempt} {q['test_set']}/{q['qid']}: {type(e).__name__}: {str(e)[:200]}", flush=True)
                time.sleep(delay + random.uniform(0, delay / 2))
                delay = min(delay * 2, 300)
        print(f"  GAVE UP {q['test_set']}/{q['qid']} after 8 attempts (not cached; rerun to retry)", flush=True)

    todo = [q for ts in test_sets for q in load_questions(ts) if not cache_path(model, ts, q["qid"]).exists()]
    if limit:
        todo = todo[:limit]
    print(f"{model} (sync, {mcfg['id']}): {len(todo)} questions to answer, {concurrency} concurrent; "
          f"spend so far ${budget.spent:.3f} of ${budget.limit:.2f}", flush=True)
    with cf.ThreadPoolExecutor(concurrency) as ex:
        list(ex.map(one, todo))
    print(f"{model}: {stats['done']} answered this run, {stats['parse_fail']} parse failures, "
          f"{stats['errors']} retried errors; total spend ${budget.spent:.3f}", flush=True)
    if stop_reason:
        print(f"STOPPED: {stop_reason[0]}", flush=True)
        return 2
    left = sum(not cache_path(model, ts, q["qid"]).exists() for ts in test_sets for q in load_questions(ts))
    print(f"{model}: {left} questions still unanswered", flush=True)
    return 0 if left == 0 or limit else 1


# ----------------------------------------------------------------------------- batch route


def batch_state_path(model: str) -> Path:
    return RESULTS / model / "batches.json"


def load_state(model: str) -> dict:
    p = batch_state_path(model)
    return json.loads(p.read_text()) if p.exists() else {"batches": []}


def api(method: str, url: str, key: str, **kw) -> requests.Response:
    delay = 5.0
    for attempt in range(8):
        try:
            r = requests.request(method, url, headers={"Authorization": f"Bearer {key}"}, timeout=300, **kw)
        except requests.RequestException as e:
            print(f"  {method} {url}: {type(e).__name__}; retrying", flush=True)
        else:
            if r.status_code == 402:
                raise Stop(f"HTTP 402 from OpenRouter (credit or key limit): {r.text[:300]}")
            if r.status_code not in (429, 500, 502, 503, 504) and not (r.status_code == 409 and "results" in url):
                return r
            print(f"  {method} {url}: HTTP {r.status_code}; retrying", flush=True)
        time.sleep(delay + random.uniform(0, delay / 2))
        delay = min(delay * 2, 300)
    raise RuntimeError(f"{method} {url} kept failing")


def custom_id(q: dict) -> str:
    return f"{q['test_set']}__{q['qid']}"


def verify_urls(qs: list[dict], base: str) -> None:
    """Every image URL must serve exactly the PNG the question was built with."""
    seen: dict[str, str] = {}
    for q in qs:
        rel = q["image"].split("renders/", 1)[1]
        if rel in seen:
            continue
        url = f"{base.rstrip('/')}/{rel}"
        r = requests.get(url, timeout=60)
        got = hashlib.sha256(r.content).hexdigest() if r.status_code == 200 else f"HTTP {r.status_code}"
        if got != q["image_sha256"]:
            raise Stop(f"image URL does not match the local PNG: {url} ({got[:16]} != {q['image_sha256'][:16]})")
        seen[rel] = url
    print(f"  verified {len(seen)} public image URLs", flush=True)


def collect(model: str, mcfg: dict, b: dict, qmap: dict, key: str, budget: Budget) -> dict:
    """Read a terminal batch's results into the cache. Returns counts."""
    n = {"cached": 0, "errors": 0}
    cursor = None
    while True:
        params = {"limit": 500, **({"cursor": cursor} if cursor else {})}
        r = api("GET", f"{API}/batches/{b['id']}/results", key, params=params)
        if r.status_code == 404 or r.status_code == 410:
            print(f"  batch {b['id']}: results unavailable (HTTP {r.status_code})", flush=True)
            break
        page = r.json()
        rows = page.get("data") or page.get("results") or []
        for row in rows:
            q = qmap.get(row.get("custom_id"))
            if q is None:
                continue
            resp = (row.get("response") or {})
            body = resp.get("body") or {}
            ok = resp.get("status_code") == 200 and body.get("choices") and not row.get("error")
            if not ok:
                n["errors"] += 1
                b.setdefault("row_errors", {})[row.get("custom_id")] = str(row.get("error") or body.get("error") or resp)[:300]
                continue
            u = body.get("usage") or {}
            cost, src = u.get("cost"), "usage.cost"
            if cost is None:
                pin, pout = PRICES[model]
                cost, src = (u.get("prompt_tokens") or 0) * pin + (u.get("completion_tokens") or 0) * pout, "token price"
            problems = safety_check(model, body, cost)
            if problems:
                raise Stop(f"{row.get('custom_id')}: " + "; ".join(problems))
            req = request_body(q, mcfg, b["image_urls"][row["custom_id"]], None)
            rec = record(model, mcfg, q, body, req, b["image_urls"][row["custom_id"]], None, "batch", cost, src,
                         {"batch_id": b["id"], "batch_request_id": row.get("id")})
            write_json_atomic(cache_path(model, q["test_set"], q["qid"]), rec)
            budget.add(float(cost or 0))
            n["cached"] += 1
        cursor = page.get("next_cursor")
        if not page.get("has_more") or not cursor:
            break
    return n


def run_batch(model: str, test_sets: list[str], base_url: str, chunk: int, in_flight: int, budget: Budget,
              limit: int | None, key: str, poll_s: int, max_attempts: int) -> int:
    mcfg = model_cfg(model)
    batch_model = mcfg["id"].removesuffix(":batch")  # the Batch API takes the base slug and resolves :batch itself
    all_q = [q for ts in test_sets for q in load_questions(ts)]
    if limit:
        all_q = all_q[:limit]
    qmap = {custom_id(q): q for q in all_q}
    verify_urls(all_q, base_url)
    state = load_state(model)
    attempts: dict[str, int] = {}
    size, min_chunk = chunk, 10  # size shrinks when the balance can't hold a full batch's worst-case cost
    for b in state["batches"]:
        for cid in b["custom_ids"]:
            attempts[cid] = attempts.get(cid, 0) + 1

    def save() -> None:
        write_json_atomic(batch_state_path(model), state)

    def pending() -> list[dict]:
        busy = {c for b in state["batches"] if not b.get("collected") for c in b["custom_ids"]}
        return [q for q in all_q if not cache_path(model, q["test_set"], q["qid"]).exists()
                and custom_id(q) not in busy and attempts.get(custom_id(q), 0) < max_attempts]

    print(f"{model} (batch, {batch_model}): {len(all_q)} questions, {len(pending())} not yet cached or submitted; "
          f"spend so far ${budget.spent:.3f} of ${budget.limit:.2f}", flush=True)
    while True:
        # 1. poll and collect open batches
        for b in state["batches"]:
            if b.get("collected"):
                continue
            d = api("GET", f"{API}/batches/{b['id']}", key).json()
            st = d.get("status")
            if st != b.get("status"):
                print(f"  batch {b['id']} ({len(b['custom_ids'])} req): {st} {d.get('request_counts')}"
                      + (f" error={d.get('error')}" if d.get("error") else ""), flush=True)
            b["status"], b["request_counts"], b["usage"], b["error"] = st, d.get("request_counts"), d.get("usage"), d.get("error")
            if st in ("completed", "failed", "expired", "cancelled"):
                n = collect(model, mcfg, b, qmap, key, budget) if st != "failed" else {"cached": 0, "errors": len(b["custom_ids"])}
                b["collected"], b["collect_counts"] = True, n
                print(f"  batch {b['id']}: collected {n['cached']} answers, {n['errors']} errors; batch usage {d.get('usage')}; "
                      f"total spend ${budget.spent:.3f}", flush=True)
                if st == "failed" and "prohibit" in str(d.get("error")).lower():
                    raise Stop(f"batch {b['id']} rejected for content: {d.get('error')}")
            save()
        # 2. submit more, up to in_flight open batches
        open_n = sum(not b.get("collected") for b in state["batches"])
        todo = pending()
        while open_n < in_flight and todo:
            budget.check()
            part, todo = todo[:size], todo[size:]
            urls = {custom_id(q): f"{base_url.rstrip('/')}/{q['image'].split('renders/', 1)[1]}" for q in part}
            body = {  # endpoint/model/provider/window must come before requests
                "endpoint": "/v1/chat/completions", "model": batch_model, "completion_window": "24h",
                **({"provider": {"only": mcfg["batch_providers"]}} if mcfg["batch_providers"] else {}),
                "requests": [{"custom_id": custom_id(q), "body": request_body(q, mcfg, urls[custom_id(q)], None)} for q in part],
            }
            try:
                r = api("POST", f"{API}/batches", key, json=body)
            except Stop as e:
                # OpenRouter holds a batch's worst-case cost (every request at max_tokens) against the balance:
                # submit a smaller batch that fits, if one of a useful size does
                m = re.search(r"estimated to cost \$(\d+(?:\.\d+)?), which exceeds your available balance of \$(\d+(?:\.\d+)?)", str(e))
                fit = int(len(part) * float(m[2]) / float(m[1]) * 0.9) if m and float(m[1]) > 0 else 0
                if fit >= min_chunk:
                    size, todo = fit, part + todo
                    print(f"  batch of {len(part)} needs ${m[1]} held, ${m[2]} available: submitting batches of {size}", flush=True)
                    continue
                todo = part + todo
                if open_n == 0:
                    raise
                # the open batches' cost estimate may be holding back credit; submit again once they finish
                print(f"  submit deferred until an open batch finishes: {str(e)[:200]}", flush=True)
                break
            if r.status_code == 403 and "limit" in r.text.lower() and open_n > 0:
                # the open batches' held cost counts as key usage until they settle: wait for them
                todo = part + todo
                print(f"  submit deferred until an open batch finishes: HTTP 403: {r.text[:160]}", flush=True)
                break
            if r.status_code not in (200, 201, 202):
                raise Stop(f"batch submit failed: HTTP {r.status_code}: {r.text[:500]}")
            d = r.json()
            for q in part:
                attempts[custom_id(q)] = attempts.get(custom_id(q), 0) + 1
            state["batches"].append({"id": d["id"], "submitted_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                                     "status": d.get("status"), "custom_ids": list(urls), "image_urls": urls,
                                     "model": d.get("model"), "provider": d.get("provider")})
            save()
            open_n += 1
            print(f"  submitted batch {d['id']}: {len(part)} requests ({d.get('model')}, {d.get('provider')})", flush=True)
        if open_n == 0 and not todo:
            break
        time.sleep(poll_s)
    left = [q for q in all_q if not cache_path(model, q["test_set"], q["qid"]).exists()]
    print(f"{model}: done; {len(left)} questions unanswered"
          + (f" (gave up after {max_attempts} attempts each)" if left else "") + f"; total spend ${budget.spent:.3f}", flush=True)
    return 0 if not left else 1


# ----------------------------------------------------------------------------- status


def status() -> int:
    from tempochart.testsets import test_sets as sets
    for mdir in sorted(p for p in RESULTS.glob("*") if p.is_dir()):
        for ts in sets():
            files = list((mdir / ts).glob("*.json"))
            if not files:
                continue
            recs = [json.loads(p.read_text()) for p in files]
            n_q = len(load_questions(ts))
            cost = sum(float(r.get("cost") or 0) for r in recs)
            pf = sum(r["parse_failure"] for r in recs)
            lim = sum(r["hit_token_limit"] for r in recs)
            print(f"{mdir.name:20s} {ts:12s} {len(recs):5d}/{n_q} answered  parse failures {pf:4d}  hit limit {lim:3d}  ${cost:.3f}")
    print(f"total spend ${total_cost():.3f}")
    return 0


def main(argv: list[str] | None = None) -> int:
    from tempochart.testsets import test_sets as sets

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("sync", "batch"):
        s = sub.add_parser(name)
        s.add_argument("--model", required=True, choices=list(load_config()["eval_models"]))
        s.add_argument("--test-sets", nargs="*", default=list(sets()))
        s.add_argument("--limit", type=int, help="only the first N questions (smoke test)")
        s.add_argument("--budget", type=float, default=11.0, help="stop when all cached responses together cost this much (US$)")
        s.add_argument("--qids", nargs="+", help="answer only these questions")
        s.add_argument("--results-dir", type=Path, help="cache under this directory instead of results/")
    sub.choices["sync"].add_argument("--concurrency", type=int, default=10)
    b = sub.choices["batch"]
    b.add_argument("--image-base-url", required=True, help="public URL that serves <test_set>/<chart_id>.png")
    b.add_argument("--chunk", type=int, default=300, help="requests per batch")
    b.add_argument("--in-flight", type=int, default=2, help="open batches at a time")
    b.add_argument("--poll", type=int, default=60, help="seconds between polls")
    b.add_argument("--max-attempts", type=int, default=3, help="submissions per question before giving up")
    sub.add_parser("status")
    args = ap.parse_args(argv)
    if args.cmd == "status":
        return status()
    global RESULTS, QIDS
    if args.results_dir:
        RESULTS = args.results_dir if args.results_dir.is_absolute() else ROOT / args.results_dir
    if args.qids:
        QIDS = set(args.qids)
        found = {q["qid"] for ts in args.test_sets for q in load_questions(ts)}
        if missing := QIDS - found:
            print(f"unknown question ids for {args.test_sets}: {sorted(missing)}", file=sys.stderr)
            return 1
    load_dotenv(ROOT / ".env")
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not key:
        print("OPENROUTER_API_KEY is empty in .env", file=sys.stderr)
        return 1
    budget = Budget(args.budget)
    try:
        if args.cmd == "sync":
            return run_sync(args.model, args.test_sets, args.concurrency, budget, args.limit, key)
        return run_batch(args.model, args.test_sets, args.image_base_url, args.chunk, args.in_flight, budget,
                         args.limit, key, args.poll, args.max_attempts)
    except Stop as e:
        print(f"STOPPED: {e}", flush=True)
        return 2


if __name__ == "__main__":
    sys.exit(main())
