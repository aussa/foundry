#!/usr/bin/env python3
"""Build Twilight Princess carved stone sarcophagus (stepped plinth, coffined stone chest & slightly ajar carved lid)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Carved stone temple/crypt sarcophagus (0.98w x 2.15l x 0.82h)
# 1. Stepped stone base plinth
add_box(bm, uv_layer, (1.06, 2.24, 0.12), (0.0, 0.0, 0.06), mat_idx=0, bevel=0.015)

# 2. Hollow stone coffin box (walls + dark interior)
add_box(bm, uv_layer, (0.90, 2.04, 0.50), (0.0, 0.0, 0.37), mat_idx=0, bevel=0.018)
# Recessed carved side panels & gold trim inlays
for sx in (-0.455, 0.455):
    add_box(bm, uv_layer, (0.02, 1.72, 0.28), (sx, 0.0, 0.37), mat_idx=1, bevel=0.006)
    add_box(bm, uv_layer, (0.025, 1.56, 0.04), (sx, 0.0, 0.37), mat_idx=2)

# 3. Heavy beveled stone lid resting slightly askew on top (rot_z = 0.08 rad)
add_box(bm, uv_layer, (0.96, 2.12, 0.14), (0.05, 0.02, 0.69), rot_z=0.08, mat_idx=0, bevel=0.025)
add_box(bm, uv_layer, (0.76, 1.88, 0.07), (0.05, 0.02, 0.78), rot_z=0.08, mat_idx=1, bevel=0.020)
# Carved royal sword/crest relief on top of lid
add_box(bm, uv_layer, (0.08, 1.32, 0.03), (0.05, 0.02, 0.825), rot_z=0.08, mat_idx=2, bevel=0.005)
add_box(bm, uv_layer, (0.42, 0.08, 0.03), (0.08, -0.32, 0.825), rot_z=0.08, mat_idx=2, bevel=0.005)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="sarcophagus",
        materials=[
            {"name": "tp_sarc_stone", "rgba": [0.48, 0.47, 0.44, 1.0], "roughness": 0.88, "tint": [0.48, 0.47, 0.44]},
            {"name": "tp_sarc_dark",  "rgba": [0.36, 0.35, 0.33, 1.0], "roughness": 0.90, "tint": [0.36, 0.35, 0.33]},
            {"name": "tp_sarc_gold",  "rgba": [0.78, 0.62, 0.26, 1.0], "roughness": 0.38, "metallic": 0.80, "tint": [0.78, 0.62, 0.26]},
        ],
        donor_map={
            "tp_sarc_stone": "stone_dark",
            "tp_sarc_dark":  "stone_dark",
            "tp_sarc_gold":  "gold_ornate",
        },
        size_units=225,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
