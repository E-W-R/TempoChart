"""Minimal client for the StatCan Web Data Service (WDS) REST API.

https://www.statcan.gc.ca/en/developers/wds/user-guide
"""

from __future__ import annotations

import datetime as dt
import time
from typing import Any

import requests

BASE = "https://www150.statcan.gc.ca/t1/wds/rest"
_SESSION = requests.Session()
_SESSION.headers["User-Agent"] = "tempochart-benchmark/0.1"


def _request(method: str, endpoint: str, payload: Any = None, retries: int = 4, timeout: int = 90) -> Any:
    url = f"{BASE}/{endpoint}"
    for attempt in range(retries + 1):
        try:
            if method == "GET":
                r = _SESSION.get(url, timeout=timeout)
            else:
                r = _SESSION.post(url, json=payload, timeout=timeout)
            if r.status_code in (429, 500, 502, 503, 504):
                raise requests.HTTPError(f"{r.status_code} from {endpoint}", response=r)
            r.raise_for_status()
            return r.json()
        except (requests.ConnectionError, requests.Timeout, requests.HTTPError):
            if attempt == retries:
                raise
            time.sleep(2**attempt)
    raise AssertionError("unreachable")


def _chunks(xs: list, n: int):
    for i in range(0, len(xs), n):
        yield xs[i : i + n]


def get_cube_metadata(product_ids: list[str]) -> dict[str, dict]:
    """productId -> cube metadata object (releaseTime, cubeEndDate, frequencyCode, dimension, ...)."""
    out: dict[str, dict] = {}
    for chunk in _chunks(list(product_ids), 50):
        resp = _request("POST", "getCubeMetadata", [{"productId": int(p)} for p in chunk])
        for item in resp:
            if item.get("status") != "SUCCESS":
                raise RuntimeError(f"getCubeMetadata failed: {item}")
            obj = item["object"]
            out[str(obj["productId"])] = obj
    return out


def parse_release_time(s: str) -> dt.datetime:
    """WDS release times look like '2026-11-16T08:30' (Eastern time, no offset)."""
    return dt.datetime.fromisoformat(s)
