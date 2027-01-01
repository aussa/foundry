#!/usr/bin/env python3
"""Build Twilight Princess two-handed greatsword (long broad steel blade, winged gold crossguard, leather grip & pommel)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Two-handed greatsword lying flat along Y (1.45m long)
add_tube(bm, uv_layer, [(0.0, -0.42, 0.03), (0.0, -0.10, 0.03)], 0.020, segs=8, samples=2, mat_idx=2)
add_sphere(bm, uv_layer, (0.0, -0.45, 0.03), 0.036, segs=10, rings=6, mat_idx=1)
add_tube(bm, uv_layer, [(-0.22, -0.05, 0.03), (0.0, -0.09, 0.03), (0.22, -0.05, 0.03)], [0.014, 0.026, 0.014], segs=6, samples=5, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, -0.08, 0.03), (0.0, 0.85, 0.03), (0.0, 1.02, 0.03)], [(0.012, 0.054), (0.010, 0.044), (0.002, 0.003)], segs=6, samples=5, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="sword_great",
        materials=[
            {"name": "tp_swd_steel",   "rgba": [0.72, 0.74, 0.78, 1.0], "roughness": 0.24, "metallic": 0.92, "tint": [0.72, 0.74, 0.78]},
            {"name": "tp_swd_gold",    "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.88, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_swd_leather", "rgba": [0.34, 0.20, 0.12, 1.0], "roughness": 0.72, "tint": [0.34, 0.20, 0.12]},
        ],
        donor_map={"tp_swd_steel": "iron_forged", "tp_swd_gold": "gold_ornate", "tp_swd_leather": "wood_dark"},
        size_units=150,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
