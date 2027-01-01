from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import random

rng = random.Random(27)

# Organic layered golden farm haystack (1.60m wide x 1.50m tall):
# Multi-tiered stepped straw dome with ruffled thatch silhouette, central wooden stake & dense protruding straw stalks
segs = 20
levels = [
    (0.00, 0.78, 0.03),
    (0.16, 0.82, 0.04),
    (0.36, 0.76, 0.04),
    (0.58, 0.70, 0.04),
    (0.82, 0.58, 0.04),
    (1.06, 0.42, 0.03),
    (1.26, 0.24, 0.02),
    (1.40, 0.09, 0.01),
]
rings = []
for il, (z, r_base, ruff) in enumerate(levels):
    ring = []
    for j in range(segs):
        a = (j / segs) * 2.0 * math.pi
        r = r_base + ruff * math.sin(a * 5.0 + il * 1.3) + ruff * 0.5 * math.cos(a * 3.0 - il)
        ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z)))
    rings.append(ring)

connect_rings(bm, uv_layer, rings, lambda i: i % 2, u_fn=4.0)
cap_ring(bm, uv_layer, rings[0], 1, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0, flip=False)

# Central wooden stacking pole peeking slightly out the peak
add_tube(bm, uv_layer, [(0.0, 0.0, 1.32), (0.01, -0.01, 1.62)], [0.032, 0.026], segs=7, samples=3, mat_idx=2)

# 36 overlapping golden straw wisps & thatch bundles draping downward around all tiers
for i in range(36):
    a = (i / 36.0) * 2.0 * math.pi + rng.uniform(-0.12, 0.12)
    ca, sa = math.cos(a), math.sin(a)
    z0 = rng.uniform(0.18, 1.30)
    r0 = 0.80 * (1.0 - (z0 / 1.48) ** 1.15)
    ln = rng.uniform(0.12, 0.22)
    add_tube(
        bm, uv_layer,
        [(ca * r0, sa * r0, z0), (ca * (r0 + ln * 0.6), sa * (r0 + ln * 0.6), z0 - ln * 0.25), (ca * (r0 + ln), sa * (r0 + ln), max(0.01, z0 - ln * 0.65))],
        [0.018, 0.011, 0.003], segs=4, samples=3, mat_idx=i % 2,
    )
'''


def build():
    build_asset(
        out_dir=HERE,
        name="haystack",
        materials=[
            {"name": "tp_hstk_straw", "rgba": [0.86, 0.72, 0.30, 1.0], "roughness": 0.92, "tint": [0.92, 0.78, 0.34]},
            {"name": "tp_hstk_tuft",  "rgba": [0.74, 0.58, 0.22, 1.0], "roughness": 0.94, "tint": [0.80, 0.64, 0.26]},
            {"name": "tp_hstk_pole",  "rgba": [0.42, 0.30, 0.18, 1.0], "roughness": 0.88, "tint": [0.46, 0.32, 0.19]},
        ],
        donor_map={
            "tp_hstk_straw": "wood_plank",
            "tp_hstk_tuft":  "wood_plank",
            "tp_hstk_pole":  "wood_dark",
        },
        size_units=165,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
