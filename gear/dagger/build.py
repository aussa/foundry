#!/usr/bin/env python3
"""Build Twilight Princess steel belt dagger (tapered double-edged blade, brass crossguard, leather grip & pommel)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Belt dagger lying flat along Y (0.42m total length)
add_tube(bm, uv_layer, [(0.0, -0.14, 0.02), (0.0, -0.02, 0.02)], 0.015, segs=8, samples=2, mat_idx=2)  # leather grip
add_sphere(bm, uv_layer, (0.0, -0.155, 0.02), 0.022, segs=8, rings=5, mat_idx=1)  # brass pommel
add_box(bm, uv_layer, (0.11, 0.022, 0.024), (0.0, -0.01, 0.02), mat_idx=1, bevel=0.005)  # crossguard
add_tube(bm, uv_layer, [(0.0, 0.0, 0.02), (0.0, 0.22, 0.02), (0.0, 0.28, 0.02)], [(0.007, 0.024), (0.005, 0.016), (0.001, 0.002)], segs=6, samples=4, mat_idx=0)  # blade

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="dagger",
        materials=[
            {"name": "tp_dag_steel",   "rgba": [0.72, 0.74, 0.78, 1.0], "roughness": 0.24, "metallic": 0.92, "tint": [0.72, 0.74, 0.78]},
            {"name": "tp_dag_brass",   "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.32, "metallic": 0.86, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_dag_leather", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.70, "tint": [0.36, 0.22, 0.12]},
        ],
        donor_map={"tp_dag_steel": "iron_forged", "tp_dag_brass": "gold_ornate", "tp_dag_leather": "wood_dark"},
        size_units=45,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
