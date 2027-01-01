from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Distinct heart-shaped peach: wider upper shoulders, pointed tip at top, deep vertical cleft crease, warm blush
PROFILE = [
    (0.004, 0.004), (0.020, 0.000), (0.042, 0.014), (0.052, 0.038),
    (0.050, 0.064), (0.038, 0.086), (0.022, 0.100), (0.007, 0.108), (0.002, 0.110),
]
SEGS = 22
rings = []
for r, z in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        ang = a if a <= math.pi else a - 2 * math.pi
        # Deep characteristic peach cleft along a = 0
        cleft = 1.0 - 0.24 * math.exp(-((ang / 0.32) ** 2)) * math.sin(math.pi * z / 0.110)
        ring.append(bm.verts.new((r * cleft * math.cos(a), r * cleft * math.sin(a), z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Short stem + leaf tucked at base/shoulder
add_lathe(bm, uv_layer, [(0.004, 0.000), (0.003, 0.012)], segs=6, mat_fn=1)
add_card(bm, uv_layer, (0.006, 0.0, 0.098), (0.030, 0.014, 0.112), (0.054, 0.002, 0.100), (0.030, -0.014, 0.110), 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="peach",
        materials=[
            {"name": "tp_peach_skin", "rgba": [0.96, 0.58, 0.44, 1.0], "roughness": 0.72, "tint": [1.0, 0.56, 0.42], "wrap": "mirror"},
            {"name": "tp_peach_stem", "rgba": [0.36, 0.24, 0.14, 1.0], "roughness": 0.85},
            {"name": "tp_peach_leaf", "rgba": [0.22, 0.50, 0.18, 1.0], "roughness": 0.70},
        ],
        donor_map={
            "tp_peach_skin": "ceramic_cream",
            "tp_peach_stem": "wood_dark",
            "tp_peach_leaf": "foliage_green",
        },
        size_units=11,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
