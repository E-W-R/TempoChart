"""Helpers chart modules may import (the only tempochart import the contract allows):

    from tempochart.charts.helpers import provinces, map_features, treemap_layout, kde

Frozen once charts use them: their output feeds committed charts.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

import numpy as np

_CANADA = Path(__file__).with_name("assets") / "canada.json"


@lru_cache(maxsize=1)
def _canada() -> list[dict]:
    return json.loads(_CANADA.read_text())


def provinces(territories: bool = True) -> list[dict]:
    """One dict per province: `name` (as in GEO), `abbr` ("ON"), `polygons` (list of [[x, y], ...] rings, km,
    y up, equal aspect), `anchor` (a point inside it) and `label` (where its label goes; for PE, NS and NB this
    is at sea, so draw a thin line from `label` to `anchor`). territories=False leaves out YT, NT and NU."""
    return [dict(p) for p in _canada() if territories or not p["territory"]]


def map_features(values: dict, territories: bool = True, key: str = "value") -> list[dict]:
    """GeoJSON features for alt.Data(values=...): properties `name`, `abbr` and, where `values` has the
    province, `key` = values[name] (a number or a class name). Use with
    .project(type="identity", reflectY=True)."""
    out = []
    for p in provinces(territories):
        props = {"name": p["name"], "abbr": p["abbr"]}
        if p["name"] in values:
            v = values[p["name"]]
            props[key] = v if isinstance(v, str) else float(v)
        out.append({"type": "Feature", "properties": props,
                    "geometry": {"type": "MultiPolygon", "coordinates": [[ring] for ring in p["polygons"]]}})
    return out


def treemap_layout(values, x: float = 0.0, y: float = 0.0, width: float = 1.0, height: float = 1.0) -> list[tuple]:
    """Squarified treemap: one (x, y, w, h) rectangle per value, in the order given, areas proportional to
    the values, filling the box. Lay out groups first, then each group's members inside its rectangle."""
    vals = np.asarray(list(values), dtype=float)
    if len(vals) == 0:
        return []
    if not (np.isfinite(vals).all() and (vals >= 0).all() and vals.sum() > 0):
        raise ValueError("treemap values must be finite, non-negative and not all zero")
    order = np.argsort(-vals, kind="stable")
    areas = vals[order] * (width * height / vals.sum())
    rects: list[tuple] = [(x, y, 0.0, 0.0)] * len(vals)

    def worst(row, side):
        s = sum(row)
        return max(max(side * side * a / (s * s), s * s / (side * side * a)) for a in row)

    i = 0
    n = int((areas > 0).sum())  # zero values keep an empty rectangle
    while i < n:
        side = min(width, height)
        row = [areas[i]]
        j = i + 1
        while j < n and worst(row + [areas[j]], side) <= worst(row, side):
            row.append(areas[j])
            j += 1
        s = sum(row)
        if width >= height:  # a column of width s / height at the left
            w, yy = s / height, y
            for k, a in enumerate(row):
                rects[order[i + k]] = (x, yy, w, a / w)
                yy += a / w
            x, width = x + w, width - w
        else:  # a row of height s / width at the bottom
            h, xx = s / width, x
            for k, a in enumerate(row):
                rects[order[i + k]] = (xx, y, a / h, h)
                xx += a / h
            y, height = y + h, height - h
        i = j
    return rects


def kde(values, grid, bandwidth: float | None = None) -> np.ndarray:
    """Gaussian kernel density of `values` at `grid` (Silverman's bandwidth by default)."""
    v, g = np.asarray(values, dtype=float), np.asarray(grid, dtype=float)
    if bandwidth is None:
        q75, q25 = np.percentile(v, [75, 25])
        spreads = [s for s in (v.std(ddof=1), (q75 - q25) / 1.34) if s > 0]
        bandwidth = 0.9 * min(spreads) * len(v) ** -0.2 if spreads else 1.0
    z = (g[:, None] - v[None, :]) / bandwidth
    return np.exp(-0.5 * z * z).sum(axis=1) / (len(v) * bandwidth * np.sqrt(2 * np.pi))
