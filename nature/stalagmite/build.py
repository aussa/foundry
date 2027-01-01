#!/usr/bin/env python3
"""Build Twilight Princess cave floor stalagmite (clustered fluted mineral limestone spires)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

spires = [
    ( 0.00,  0.00, 1.65, 0.28),
    (-0.26, -0.14, 1.05, 0.18),
    ( 0.24,  0.12, 0.88, 0.16),
    ( 0.14, -0.24, 0.62, 0.13),
]
for cx, cy, h, r0 in spires:
    prof = [(r0, 0.00), (r0 * 0.78, h * 0.28), (r0 * 0.50, h * 0.62), (r0 * 0.22, h * 0.88), (0.015, h)]
    add_lathe(bm, uv_layer, prof, segs=9, center=(cx, cy, 0.0), mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="stalagmite",
        materials=[
            {"name": "tp_stag_stone", "rgba": [0.50, 0.47, 0.42, 1.0], "roughness": 0.85, "tint": [0.50, 0.47, 0.42]},
        ],
        donor_map={"tp_stag_stone": "stone_dark"},
        size_units=170,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
