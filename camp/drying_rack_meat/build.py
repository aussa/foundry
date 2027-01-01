#!/usr/bin/env python3
"""Build Twilight Princess camp meat/hide drying rack (lashed timber frame, stretched animal hide & hanging meat strips)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Rustic lashed timber camp drying rack (1.45m wide x 1.32m tall)
for sx in (-0.64, 0.64):
    add_tube(bm, uv_layer, [(sx, -0.36, 0.0), (sx, 0.0, 1.30)], [0.036, 0.028], segs=7, samples=2, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.36, 0.0), (sx, 0.0, 1.30)], [0.036, 0.028], segs=7, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-0.76, 0.0, 1.20), (0.76, 0.0, 1.20)], 0.028, segs=8, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-0.68, 0.0, 0.34), (0.68, 0.0, 0.34)], 0.022, segs=7, samples=2, mat_idx=0)

# Stretched tanned hide tied to the left half of the rack (x in [-0.52, 0.04], z in [0.42, 1.12])
add_box(bm, uv_layer, (0.52, 0.018, 0.66), (-0.24, 0.0, 0.77), mat_idx=1, bevel=0.008)
# Corner tie cords stretching hide to top & bottom bars
for tx, tz, bx, bz in [
    (-0.48, 1.08, -0.54, 1.20), (0.00, 1.08, 0.04, 1.20),
    (-0.48, 0.46, -0.54, 0.34), (0.00, 0.46, 0.04, 0.34),
]:
    add_tube(bm, uv_layer, [(tx, 0.0, tz), (bx, 0.0, bz)], 0.006, segs=4, samples=2, mat_idx=3)

# Three smoked meat strips hanging by twine on the right half (x = 0.20, 0.36, 0.50)
for i, mx in enumerate((0.20, 0.36, 0.50)):
    add_tube(bm, uv_layer, [(mx, 0.0, 1.21), (mx, 0.0, 1.04)], 0.005, segs=4, samples=2, mat_idx=3)
    add_tube(bm, uv_layer, [(mx, 0.0, 1.05), (mx, 0.01, 0.88), (mx, -0.01, 0.72 - (i % 2) * 0.06)], [(0.014, 0.032), (0.018, 0.044), (0.012, 0.026)], segs=7, samples=6, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="drying_rack_meat",
        materials=[
            {"name": "tp_mrack_wood", "rgba": [0.42, 0.29, 0.18, 1.0], "roughness": 0.88, "tint": [0.42, 0.29, 0.18]},
            {"name": "tp_mrack_hide", "rgba": [0.64, 0.46, 0.28, 1.0], "roughness": 0.82, "tint": [0.64, 0.46, 0.28]},
            {"name": "tp_mrack_meat", "rgba": [0.54, 0.20, 0.16, 1.0], "roughness": 0.65, "tint": [0.54, 0.20, 0.16]},
            {"name": "tp_mrack_rope", "rgba": [0.68, 0.56, 0.36, 1.0], "roughness": 0.88, "tint": [0.68, 0.56, 0.36]},
        ],
        donor_map={
            "tp_mrack_wood": "wood_dark",
            "tp_mrack_hide": "ceramic_cream",
            "tp_mrack_meat": "ceramic_cream",
            "tp_mrack_rope": "wood_plank",
        },
        size_units=155,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
