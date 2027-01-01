#!/usr/bin/env python3
"""Build Twilight Princess wooden-shafted spear (long tapered ash shaft, leaf-shaped steel spearhead & crimson tassel)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

add_tube(bm, uv_layer, [(0.0, -0.98, 0.025), (0.0, 0.66, 0.025)], 0.020, segs=8, samples=4, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, 0.64, 0.025), (0.0, 0.76, 0.025), (0.0, 0.98, 0.025)], [(0.014, 0.022), (0.010, 0.044), (0.002, 0.003)], segs=6, samples=4, mat_idx=1)
add_sphere(bm, uv_layer, (0.0, 0.62, 0.025), 0.032, segs=8, rings=4, scale=(1.0, 1.4, 1.0), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="spear",
        materials=[
            {"name": "tp_spr_wood",   "rgba": [0.54, 0.38, 0.22, 1.0], "roughness": 0.78, "tint": [0.54, 0.38, 0.22]},
            {"name": "tp_spr_steel",  "rgba": [0.72, 0.74, 0.78, 1.0], "roughness": 0.24, "metallic": 0.92, "tint": [0.72, 0.74, 0.78]},
            {"name": "tp_spr_tassel", "rgba": [0.72, 0.18, 0.16, 1.0], "roughness": 0.85, "tint": [0.72, 0.18, 0.16]},
        ],
        donor_map={"tp_spr_wood": "wood_plank", "tp_spr_steel": "iron_forged", "tp_spr_tassel": "ceramic_cream"},
        size_units=200,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
