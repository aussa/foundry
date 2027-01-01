#!/usr/bin/env python3
"""Build Twilight Princess folding campaign map table (crossed X-legs, plank tabletop, unrolled Hyrule map & brass compass)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Folding wooden campaign map table: 1.24m wide (X) x 0.78m deep (Y) x 0.76m tall (Z)
# 1. Crossed folding X-legs on ±X ends + central stretcher bar
for sx in (-0.50, 0.50):
    add_tube(bm, uv_layer, [(sx, -0.32, 0.0), (sx,  0.30, 0.73)], 0.026, segs=6, samples=2, mat_idx=1)
    add_tube(bm, uv_layer, [(sx,  0.32, 0.0), (sx, -0.30, 0.73)], 0.026, segs=6, samples=2, mat_idx=1)
    # Iron pivot bolt at center of X
    add_sphere(bm, uv_layer, (sx, 0.0, 0.365), 0.028, segs=8, rings=4, mat_idx=4)
add_tube(bm, uv_layer, [(-0.52, 0.0, 0.365), (0.52, 0.0, 0.365)], 0.022, segs=6, samples=2, mat_idx=1)

# 2. Planked folding tabletop (z = 0.72..0.76)
for i in range(4):
    py = -0.285 + i * 0.19
    add_box(bm, uv_layer, (1.24, 0.175, 0.038), (0.0, py, 0.742), mat_idx=0, bevel=0.005)
# Under-table battens
for sx in (-0.50, 0.50):
    add_box(bm, uv_layer, (0.06, 0.72, 0.035), (sx, 0.0, 0.712), mat_idx=1)

# 3. Unrolled parchment campaign map pinned flat on tabletop + curled scroll edges + brass weights & compass
add_box(bm, uv_layer, (0.76, 0.52, 0.008), (-0.06, 0.0, 0.765), mat_idx=2)
for sx in (-0.44, 0.32):
    add_tube(bm, uv_layer, [(sx, -0.26, 0.776), (sx, 0.26, 0.776)], 0.016, segs=8, samples=2, mat_idx=2)
# Small brass compass & paperweight on right side of table
add_lathe(bm, uv_layer, [(0.055, 0.761), (0.055, 0.785), (0.045, 0.790), (0.002, 0.790)], segs=12, center=(0.45, -0.14, 0.0), mat_idx=3)
# 3 tiny tactical wooden/gold markers on the map
for mx, my in [(-0.22, 0.08), (0.04, -0.06), (0.14, 0.12)]:
    add_lathe(bm, uv_layer, [(0.018, 0.768), (0.008, 0.815), (0.014, 0.828), (0.002, 0.835)], segs=8, center=(mx, my, 0.0), mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="map_table_field",
        materials=[
            {"name": "tp_mtab_top",   "rgba": [0.58, 0.42, 0.26, 1.0], "roughness": 0.80, "tint": [0.58, 0.42, 0.26]},
            {"name": "tp_mtab_leg",   "rgba": [0.40, 0.27, 0.16, 1.0], "roughness": 0.84, "tint": [0.40, 0.27, 0.16]},
            {"name": "tp_mtab_map",   "rgba": [0.88, 0.80, 0.62, 1.0], "roughness": 0.88, "tint": [0.88, 0.80, 0.62]},
            {"name": "tp_mtab_brass", "rgba": [0.86, 0.68, 0.26, 1.0], "roughness": 0.30, "metallic": 0.86, "tint": [0.86, 0.68, 0.26]},
            {"name": "tp_mtab_iron",  "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.45, "metallic": 0.84, "tint": [0.26, 0.27, 0.30]},
        ],
        donor_map={
            "tp_mtab_top":   "wood_plank",
            "tp_mtab_leg":   "wood_dark",
            "tp_mtab_map":   "ceramic_cream",
            "tp_mtab_brass": "gold_ornate",
            "tp_mtab_iron":  "iron_forged",
        },
        size_units=130,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
