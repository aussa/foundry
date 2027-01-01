#!/usr/bin/env python3
"""Build Twilight Princess leather/wood traveler's canteen (flat-sided round flask, cork stopper, brass collar & strap)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Flat-sided round leather-wrapped traveler's water canteen standing upright (0.24m tall)
# 1. Lenticular flat-sided round flask body (flattened along Y)
add_sphere(bm, uv_layer, (0.0, 0.0, 0.095), 0.095, segs=18, rings=10, scale=(1.0, 0.46, 1.0), mat_idx=0)
# Raised stitched leather perimeter rim
rim_pts = [(0.096 * math.cos(2 * math.pi * j / 20), 0.0, 0.095 + 0.096 * math.sin(2 * math.pi * j / 20)) for j in range(21)]
add_tube(bm, uv_layer, rim_pts, 0.012, segs=6, samples=20, mat_idx=1)

# 2. Brass spout neck & wooden cork stopper at top (z = 0.185..0.245)
add_lathe(bm, uv_layer, [(0.024, 0.185), (0.026, 0.215), (0.022, 0.222)], segs=12, mat_idx=2)
add_lathe(bm, uv_layer, [(0.018, 0.218), (0.022, 0.248), (0.002, 0.250)], segs=10, mat_idx=3)

# 3. Brass strap loops on shoulders & looped leather carry strap resting beside the flask
for sx in (-0.072, 0.072):
    add_sphere(bm, uv_layer, (sx, 0.0, 0.165), 0.014, segs=8, rings=4, mat_idx=2)
strap_pts = [
    (-0.072, 0.0, 0.165), (-0.13, -0.02, 0.12), (-0.15, -0.04, 0.03),
    (-0.06, -0.08, 0.01), (0.08, -0.08, 0.01), (0.14, -0.03, 0.05),
    (0.12, -0.01, 0.13), (0.072, 0.0, 0.165),
]
add_tube(bm, uv_layer, strap_pts, (0.004, 0.012), segs=6, samples=18, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="canteen",
        materials=[
            {"name": "tp_cant_leather", "rgba": [0.50, 0.31, 0.17, 1.0], "roughness": 0.68, "tint": [0.50, 0.31, 0.17]},
            {"name": "tp_cant_strap",   "rgba": [0.34, 0.20, 0.11, 1.0], "roughness": 0.65, "tint": [0.34, 0.20, 0.11]},
            {"name": "tp_cant_brass",   "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.86, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_cant_cork",    "rgba": [0.74, 0.56, 0.34, 1.0], "roughness": 0.85, "tint": [0.74, 0.56, 0.34]},
        ],
        donor_map={
            "tp_cant_leather": "wood_dark",
            "tp_cant_strap":   "wood_dark",
            "tp_cant_brass":   "gold_ornate",
            "tp_cant_cork":    "wood_plank",
        },
        size_units=28,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
