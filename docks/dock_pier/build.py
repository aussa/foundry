#!/usr/bin/env python3
"""Build Twilight Princess timber dock pier section (4 pilings, cross-bracing, stringers & weathered deck planks)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Modular timber dock pier section: 2.0m wide (X) x 2.0m long (Y), deck at z = 1.05m
# 1. Four heavy timber pilings rising slightly above the deck as corner bollards
for sx in (-0.86, 0.86):
    for sy in (-0.82, 0.82):
        h = 1.38 if (sx > 0 and sy < 0) else 1.26
        add_tube(bm, uv_layer, [(sx, sy, 0.0), (sx, sy, h)], [0.115, 0.105], segs=10, samples=3, mat_idx=1)
        # Iron band near top of piling
        add_tube(bm, uv_layer, [(sx, sy, h - 0.10), (sx, sy, h - 0.06)], 0.110, segs=10, samples=2, mat_idx=2)

# 2. Longitudinal stringers & cross-beams supporting the deck
for sx in (-0.86, 0.0, 0.86):
    add_box(bm, uv_layer, (0.12, 1.96, 0.14), (sx, 0.0, 0.94), mat_idx=1, bevel=0.008)
for sy in (-0.82, 0.82):
    add_box(bm, uv_layer, (1.88, 0.12, 0.14), (0.0, sy, 0.82), mat_idx=1, bevel=0.008)

# Diagonal X-brace on the front (-Y) face between pilings
add_tube(bm, uv_layer, [(-0.84, -0.82, 0.18), (0.84, -0.82, 0.80)], 0.045, segs=6, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(0.84, -0.82, 0.18), (-0.84, -0.82, 0.80)], 0.045, segs=6, samples=2, mat_idx=1)

# 3. Ten weathered deck planks laid across X with small natural gaps & subtle height variation
for i in range(10):
    py = -0.90 + i * 0.20
    dz = 0.004 * math.sin(i * 1.9)
    add_box(bm, uv_layer, (2.02, 0.175, 0.048), (0.0, py, 1.035 + dz), mat_idx=0, bevel=0.005, uv_scale=2.0)

# 4. Wrapped mooring rope around the tall front-right corner piling
for k in range(3):
    rz = 1.12 + k * 0.032
    pts = [(0.86 + 0.122 * math.cos(2 * math.pi * j / 12), -0.82 + 0.122 * math.sin(2 * math.pi * j / 12), rz) for j in range(13)]
    add_tube(bm, uv_layer, pts, 0.016, segs=6, samples=12, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="dock_pier",
        materials=[
            {"name": "tp_pier_plank", "rgba": [0.56, 0.44, 0.30, 1.0], "roughness": 0.86, "tint": [0.56, 0.44, 0.30]},
            {"name": "tp_pier_piling", "rgba": [0.36, 0.27, 0.18, 1.0], "roughness": 0.90, "tint": [0.36, 0.27, 0.18]},
            {"name": "tp_pier_iron",  "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.48, "metallic": 0.82, "tint": [0.26, 0.27, 0.30]},
            {"name": "tp_pier_rope",  "rgba": [0.68, 0.56, 0.36, 1.0], "roughness": 0.88, "tint": [0.68, 0.56, 0.36]},
        ],
        donor_map={
            "tp_pier_plank":  "wood_plank",
            "tp_pier_piling": "wood_dark",
            "tp_pier_iron":   "iron_forged",
            "tp_pier_rope":   "wood_plank",
        },
        size_units=210,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
