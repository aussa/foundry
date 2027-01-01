#!/usr/bin/env python3
"""Build Twilight Princess bamboo clump (cluster of 7 segmented green bamboo stalks with raised nodes & leaf tufts)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

stalks = [
    ( 0.00,  0.00, 2.45, 0.042,  0.06,  0.03),
    (-0.14,  0.08, 2.15, 0.036, -0.14,  0.08),
    ( 0.16, -0.06, 2.28, 0.038,  0.16, -0.08),
    (-0.08, -0.15, 1.85, 0.032, -0.10, -0.16),
    ( 0.10,  0.14, 1.98, 0.034,  0.12,  0.16),
    (-0.22, -0.04, 1.62, 0.028, -0.22, -0.02),
    ( 0.04, -0.22, 1.72, 0.030,  0.06, -0.20),
]
for sx, sy, h, r, lx, ly in stalks:
    pts = [(sx, sy, 0.0), (sx + lx * 0.4, sy + ly * 0.4, h * 0.5), (sx + lx, sy + ly, h)]
    add_tube(bm, uv_layer, pts, [r, r * 0.88, r * 0.65], segs=8, samples=6, mat_idx=0)
    # Raised bamboo node rings every ~0.42m
    for k in range(1, int(h / 0.42)):
        t = (k * 0.42) / h
        nx, ny, nz = sx + lx * t, sy + ly * t, k * 0.42
        add_lathe(bm, uv_layer, [(r * 1.05, nz - 0.012), (r * 1.05, nz + 0.012)], segs=8, center=(nx, ny, 0.0), mat_idx=1, cap_bot=False, cap_top=False)
    # Leaf tufts near top
    for li in range(3):
        a = li * 2.1 + sx * 5.0
        add_tube(bm, uv_layer, [(sx + lx, sy + ly, h - 0.18), (sx + lx + 0.24 * math.cos(a), sy + ly + 0.24 * math.sin(a), h - 0.06)], [(0.006, 0.035), (0.002, 0.005)], segs=4, samples=2, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="bamboo_clump",
        materials=[
            {"name": "tp_bamb_stalk", "rgba": [0.42, 0.62, 0.24, 1.0], "roughness": 0.68, "tint": [0.42, 0.62, 0.24]},
            {"name": "tp_bamb_node",  "rgba": [0.68, 0.72, 0.36, 1.0], "roughness": 0.75, "tint": [0.68, 0.72, 0.36]},
            {"name": "tp_bamb_leaf",  "rgba": [0.28, 0.52, 0.20, 1.0], "roughness": 0.80, "tint": [0.28, 0.52, 0.20]},
        ],
        donor_map={"tp_bamb_stalk": "foliage_green", "tp_bamb_node": "wood_plank", "tp_bamb_leaf": "foliage_green"},
        size_units=250,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
