#!/usr/bin/env python3
"""Build Twilight Princess weathered stone/wood grave cross marker (stepped stone mound, bevelled cross & moss)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Weathered Kakariko graveyard stone cross marker (0.64w x 0.38d x 1.18h)
# 1. Stepped stone base plinth
add_box(bm, uv_layer, (0.56, 0.38, 0.14), (0.0, 0.0, 0.07), mat_idx=0, bevel=0.015)
add_box(bm, uv_layer, (0.38, 0.26, 0.12), (0.0, 0.0, 0.19), mat_idx=0, bevel=0.012)

# 2. Carved stone vertical shaft & horizontal crossbeam with chamfered ends
add_box(bm, uv_layer, (0.16, 0.12, 0.94), (0.0, 0.0, 0.70), mat_idx=0, bevel=0.014)
add_box(bm, uv_layer, (0.64, 0.12, 0.15), (0.0, 0.0, 0.88), mat_idx=0, bevel=0.014)
# Central carved relief ring at cross intersection
add_sphere(bm, uv_layer, (0.0, -0.055, 0.88), 0.068, segs=12, rings=5, scale=(1.0, 0.35, 1.0), mat_idx=1)

# 3. Subtle moss patches at the base
add_sphere(bm, uv_layer, (-0.20, -0.14, 0.14), 0.072, segs=7, rings=4, scale=(1.2, 0.9, 0.5), mat_idx=2)
add_sphere(bm, uv_layer, ( 0.18,  0.12, 0.14), 0.062, segs=7, rings=4, scale=(1.1, 0.8, 0.5), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="cross_grave",
        materials=[
            {"name": "tp_grav_stone", "rgba": [0.50, 0.49, 0.46, 1.0], "roughness": 0.90, "tint": [0.50, 0.49, 0.46]},
            {"name": "tp_grav_carve", "rgba": [0.36, 0.35, 0.33, 1.0], "roughness": 0.92, "tint": [0.36, 0.35, 0.33]},
            {"name": "tp_grav_moss",  "rgba": [0.32, 0.44, 0.22, 1.0], "roughness": 0.92, "tint": [0.32, 0.44, 0.22]},
        ],
        donor_map={
            "tp_grav_stone": "stone_dark",
            "tp_grav_carve": "stone_dark",
            "tp_grav_moss":  "foliage_green",
        },
        size_units=120,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
