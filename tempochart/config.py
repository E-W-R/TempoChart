"""Load config.yaml and resolve project paths."""

from __future__ import annotations

import datetime as dt
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=1)
def load_config(path: str | Path | None = None) -> dict[str, Any]:
    path = Path(path) if path else ROOT / "config.yaml"
    with open(path) as f:
        cfg = yaml.safe_load(f)
    return cfg


def as_date(x: Any) -> dt.date:
    """Accept a date, datetime, or 'YYYY-MM-DD' string ('today' allowed)."""
    if isinstance(x, dt.datetime):
        return x.date()
    if isinstance(x, dt.date):
        return x
    if isinstance(x, str) and x.lower() == "today":
        return dt.date.today()
    return dt.date.fromisoformat(str(x))


def path(key: str) -> Path:
    """Resolve a `paths.<key>` entry relative to the repo root."""
    return ROOT / load_config()["paths"][key]


def table_ids() -> list[str]:
    """8-digit table ids from urls.txt, in file order (blank lines / # comments ignored)."""
    return [tid for tid, _ in table_urls()]


def table_urls() -> list[tuple[str, str]]:
    out = []
    for line in path("urls").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        tid = Path(line).name.split("-")[0]
        if not (len(tid) == 8 and tid.isdigit()):
            raise ValueError(f"Cannot parse table id from URL: {line}")
        out.append((tid, line))
    return out


def table_override(table_id: str, key: str, default: Any = None) -> Any:
    ing = load_config().get("ingest", {})
    return (ing.get("overrides") or {}).get(table_id, {}).get(key, ing.get(key, default))
