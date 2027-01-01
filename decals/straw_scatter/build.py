#!/usr/bin/env python3
"""Build Twilight Princess strewn straw/hay scatter patch (low-profile golden straw stalks scattered on the ground)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import random
import bmesh

rng = random.Random(33)
add_lathe(bm, uv_layer, [(0.44, 0.00), (0.38, 0.018), (0.16, 0.032), (0.002, 0.038)], segs=14, mat_idx=0)
for i in range(28):
    a = rng.uniform(0, 2.0 * math.pi)
    r = rng.uniform(0.05, 0.44)
    cx, cy = r * math.cos(a), r * math.sin(a)
    ang = rng.uniform(0, 3.14)
    dx, dy = 0.14 * math.cos(ang), 0.14 * math.sin(ang)
    add_tube(bm, uv_layer, [(cx - dx, cy - dy, 0.012), (cx + dx, cy + dy, 0.022)], [0.007, 0.003], segs=4, samples=2, mat_idx=i % 2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="straw_scatter",
        materials=[
            {"name": "tp_strw_gold", "rgba": [0.86, 0.72, 0.30, 1.0], "roughness": 0.92, "tint": [0.88, 0.74, 0.32]},
            {"name": "tp_strw_dark", "rgba": [0.74, 0.58, 0.22, 1.0], "roughness": 0.94, "tint": [0.76, 0.60, 0.24]},
        ],
        donor_map={"tp_strw_gold": "wood_plank", "tp_strw_dark": "wood_plank"},
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
