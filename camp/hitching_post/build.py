#!/usr/bin/env python3
"""Build Twilight Princess wooden horse hitching post (twin timber posts, notched tie rail, iron rings & diagonal braces)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Rustic wooden horse hitching rail: 2.10m wide (X) x 1.06m tall (Z)
# 1. Twin heavy timber posts at x = ±0.86
for sx in (-0.86, 0.86):
    add_tube(bm, uv_layer, [(sx, 0.0, 0.0), (sx, 0.0, 1.06)], [0.072, 0.064], segs=8, samples=3, mat_idx=0)
    # Iron cap band
    add_lathe(bm, uv_layer, [(0.068, 0.96), (0.068, 1.01)], segs=8, center=(sx, 0.0, 0.0), mat_idx=2, cap_bot=False, cap_top=False)

# 2. Horizontal tie rail spanning across both posts + diagonal knee braces
add_tube(bm, uv_layer, [(-1.06, 0.0, 0.92), (1.06, 0.0, 0.92)], 0.052, segs=8, samples=3, mat_idx=1)
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.86, 0.0, 0.62), (sx * 0.56, 0.0, 0.92)], 0.032, segs=6, samples=2, mat_idx=0)

# 3. Two forged-iron hitching rings bolted to the front of the tie rail
for sx in (-0.36, 0.36):
    add_sphere(bm, uv_layer, (sx, -0.055, 0.92), 0.018, segs=6, rings=4, mat_idx=2)
    ring_pts = [(sx + 0.052 * math.cos(2 * math.pi * j / 12), -0.068, 0.86 + 0.052 * math.sin(2 * math.pi * j / 12)) for j in range(13)]
    add_tube(bm, uv_layer, ring_pts, 0.010, segs=6, samples=12, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="hitching_post",
        materials=[
            {"name": "tp_hitch_post", "rgba": [0.40, 0.28, 0.17, 1.0], "roughness": 0.88, "tint": [0.40, 0.28, 0.17]},
            {"name": "tp_hitch_rail", "rgba": [0.56, 0.42, 0.26, 1.0], "roughness": 0.84, "tint": [0.56, 0.42, 0.26]},
            {"name": "tp_hitch_iron", "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.45, "metallic": 0.85, "tint": [0.26, 0.27, 0.30]},
        ],
        donor_map={
            "tp_hitch_post": "wood_dark",
            "tp_hitch_rail": "wood_plank",
            "tp_hitch_iron": "iron_forged",
        },
        size_units=215,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
