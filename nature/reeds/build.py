#!/usr/bin/env python3
"""Build Twilight Princess lakeside cattails/reeds (cluster of tall green reed stalks, brown cattail heads & blades)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

reeds = [
    ( 0.00,  0.00, 1.38,  0.06,  0.02, True),
    (-0.10,  0.06, 1.24, -0.08,  0.05, True),
    ( 0.11, -0.05, 1.30,  0.10, -0.04, True),
    (-0.06, -0.10, 1.12, -0.05, -0.09, True),
    ( 0.08,  0.10, 1.18,  0.07,  0.09, False),
    (-0.14, -0.02, 0.96, -0.14,  0.00, False),
    ( 0.02, -0.14, 1.02,  0.04, -0.14, False),
]
for sx, sy, h, lx, ly, has_head in reeds:
    add_tube(bm, uv_layer, [(sx, sy, 0.0), (sx + lx * 0.4, sy + ly * 0.4, h * 0.55), (sx + lx, sy + ly, h)], [0.012, 0.010, 0.006], segs=6, samples=5, mat_idx=0)
    if has_head:
        hx, hy, hz = sx + lx * 0.85, sy + ly * 0.85, h * 0.84
        add_tube(bm, uv_layer, [(hx, hy, hz - 0.10), (hx + lx * 0.10, hy + ly * 0.10, hz + 0.10)], 0.026, segs=8, samples=3, mat_idx=1)
# Flat curving grass/reed blades around base
for i in range(8):
    a = (i / 8.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.05 * ca, 0.05 * sa, 0.0), (0.16 * ca, 0.16 * sa, 0.45), (0.30 * ca, 0.30 * sa, 0.72)], [(0.004, 0.022), (0.004, 0.018), (0.002, 0.003)], segs=4, samples=4, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="reeds",
        materials=[
            {"name": "tp_reed_stalk", "rgba": [0.34, 0.54, 0.22, 1.0], "roughness": 0.82, "tint": [0.34, 0.54, 0.22]},
            {"name": "tp_reed_head",  "rgba": [0.38, 0.22, 0.12, 1.0], "roughness": 0.92, "tint": [0.38, 0.22, 0.12]},
        ],
        donor_map={"tp_reed_stalk": "foliage_green", "tp_reed_head": "wood_dark"},
        size_units=145,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
