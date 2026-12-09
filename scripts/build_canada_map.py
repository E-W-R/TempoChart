"""Build tempochart/charts/assets/canada.json from Natural Earth 1:50m admin-1 boundaries (public domain).

    curl -L -o ne50.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_1_states_provinces.geojson
    python scripts/build_canada_map.py ne50.geojson

Lambert conformal conic (standard parallels 49N/77N, origin 63N 95W), in kilometres, so chart code can draw
plain x/y polygons with an equal aspect ratio. Rings are simplified to 3 km; islands under 1,500 km2 are
dropped (never a province's largest ring).
"""

import json
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parents[1] / "tempochart/charts/assets/canada.json"
ABBR = {"Newfoundland and Labrador": "NL", "Prince Edward Island": "PE", "Nova Scotia": "NS", "New Brunswick": "NB",
        "Quebec": "QC", "Ontario": "ON", "Manitoba": "MB", "Saskatchewan": "SK", "Alberta": "AB",
        "British Columbia": "BC", "Yukon": "YT", "Northwest Territories": "NT", "Nunavut": "NU"}
TERRITORIES = {"Yukon", "Northwest Territories", "Nunavut"}
EPS_KM, MIN_AREA = 3.0, 1500.0

r = np.radians
P1, P2, P0, L0 = r(49), r(77), r(63), r(-95)
N = np.log(np.cos(P1) / np.cos(P2)) / np.log(np.tan(np.pi / 4 + P2 / 2) / np.tan(np.pi / 4 + P1 / 2))
F = np.cos(P1) * np.tan(np.pi / 4 + P1 / 2) ** N / N


def rho(p):
    return F / np.tan(np.pi / 4 + p / 2) ** N


def project(coords):
    a = np.array(coords, dtype=float)[:, :2]
    lon, lat = r(a[:, 0]), r(a[:, 1])
    t = N * (lon - L0)
    return np.c_[rho(lat) * np.sin(t), rho(P0) - rho(lat) * np.cos(t)] * 6371


def simplify(p, eps):
    """Douglas-Peucker."""
    if len(p) < 3:
        return p
    a, b = p[0], p[-1]
    d = b - a
    length = np.hypot(*d)
    dist = np.hypot(*(p - a).T) if length == 0 else abs(d[0] * (p[:, 1] - a[1]) - d[1] * (p[:, 0] - a[0])) / length
    i = int(dist.argmax())
    return np.vstack([simplify(p[: i + 1], eps)[:-1], simplify(p[i:], eps)]) if dist[i] > eps else np.vstack([a, b])


def area(p):
    return abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1))) / 2


def inside(x, y, p):
    c = False
    for (x1, y1), (x2, y2) in zip(p, np.roll(p, 1, axis=0)):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def edge_distance(x, y, p):
    a, b = p[:-1], p[1:]
    d = b - a
    t = np.clip(((np.array([x, y]) - a) * d).sum(1) / np.maximum((d * d).sum(1), 1e-9), 0, 1)
    q = a + t[:, None] * d
    return np.hypot(q[:, 0] - x, q[:, 1] - y).min()


def interior_point(p):
    """The grid point of the ring farthest from its boundary (a good place for a label)."""
    best, best_d = None, -1.0
    for x in np.linspace(*np.percentile(p[:, 0], [0, 100]), 40):
        for y in np.linspace(*np.percentile(p[:, 1], [0, 100]), 40):
            if inside(x, y, p):
                d = edge_distance(x, y, p)
                if d > best_d:
                    best, best_d = (x, y), d
    return best


# Small Atlantic provinces: the label sits at sea, (dx, dy) km from the interior point, joined by a leader line.
OFFSETS = {"Prince Edward Island": (50, 235), "Nova Scotia": (330, -150), "New Brunswick": (-60, -330)}


def main(src):
    feats = [f for f in json.load(open(src))["features"] if f["properties"].get("admin") == "Canada"]
    out = []
    for f in feats:
        name = f["properties"]["name"].replace("Québec", "Quebec")
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        rings = sorted((project(p[0]) for p in polys), key=area, reverse=True)
        keep = [s for s in (simplify(q, EPS_KM) for i, q in enumerate(rings) if i == 0 or area(q) >= MIN_AREA) if len(s) >= 4]
        ax, ay = interior_point(keep[0])
        dx, dy = OFFSETS.get(name, (0, 0))
        out.append({
            "name": name, "abbr": ABBR[name], "territory": name in TERRITORIES,
            "polygons": [[[round(float(x), 1), round(float(y), 1)] for x, y in ring] for ring in keep],
            "anchor": [round(float(ax), 1), round(float(ay), 1)],
            "label": [round(float(ax + dx), 1), round(float(ay + dy), 1)],
        })
    assert {o["name"] for o in out} == set(ABBR), "expected 13 provinces and territories"
    out.sort(key=lambda o: list(ABBR).index(o["name"]))
    OUT.write_text(json.dumps(out, separators=(",", ":")))
    print(OUT, OUT.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
