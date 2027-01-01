#!/usr/bin/env python3
"""Build Twilight Princess carved roadside milestone (weathered arched stone marker with engraved directional runes & moss)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Carved roadside Hyrule distance stone (0.48w x 0.28d x 0.92h)
# 1. Stepped stone base plinth
add_box(bm, uv_layer, (0.54, 0.34, 0.14), (0.0, 0.0, 0.07), mat_idx=0, bevel=0.015)

# 2. Tapered rectangular stone shaft with rounded arched crown
add_box(bm, uv_layer, (0.42, 0.24, 0.58), (0.0, 0.0, 0.42), mat_idx=0, bevel=0.020)
# Rounded arched cap on top
add_tube(bm, uv_layer, [(0.0, -0.11, 0.70), (0.0, 0.11, 0.70)], 0.205, segs=16, samples=2, mat_idx=0)

# 3. Engraved directional arrow & distance lines on front face (-Y = -0.122)
add_box(bm, uv_layer, (0.24, 0.012, 0.022), (0.0, -0.122, 0.62), mat_idx=1)
add_box(bm, uv_layer, (0.18, 0.012, 0.020), (0.0, -0.122, 0.52), mat_idx=1)
add_box(bm, uv_layer, (0.22, 0.012, 0.020), (0.0, -0.122, 0.42), mat_idx=1)

# 4. Subtle moss patch hugging the base corner
add_sphere(bm, uv_layer, (-0.18, -0.12, 0.14), 0.075, segs=7, rings=4, scale=(1.3, 0.8, 0.55), mat_idx=2)
add_sphere(bm, uv_layer, ( 0.16,  0.10, 0.13), 0.065, segs=7, rings=4, scale=(1.2, 0.9, 0.50), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="milestone",
        materials=[
            {"name": "tp_mile_stone", "rgba": [0.54, 0.52, 0.49, 1.0], "roughness": 0.90, "tint": [0.54, 0.52, 0.49]},
            {"name": "tp_mile_carve", "rgba": [0.24, 0.23, 0.22, 1.0], "roughness": 0.92, "tint": [0.24, 0.23, 0.22]},
            {"name": "tp_mile_moss",  "rgba": [0.34, 0.46, 0.22, 1.0], "roughness": 0.92, "tint": [0.34, 0.46, 0.22]},
        ],
        donor_map={
            "tp_mile_stone": "stone_dark",
            "tp_mile_carve": "stone_dark",
            "tp_mile_moss":  "foliage_green",
        },
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
