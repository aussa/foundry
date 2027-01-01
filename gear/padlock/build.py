#!/usr/bin/env python3
"""Build Twilight Princess heavy forged-iron dungeon padlock (riveted iron body, brass keyhole plate & curved shackle)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Heavy forged-iron padlock standing upright (0.24m tall)
add_box(bm, uv_layer, (0.14, 0.06, 0.14), (0.0, 0.0, 0.07), mat_idx=0, bevel=0.015)
# Brass keyhole escutcheon & dark keyhole slot on front (-Y)
add_box(bm, uv_layer, (0.044, 0.012, 0.068), (0.0, -0.032, 0.07), mat_idx=1, bevel=0.004)
add_sphere(bm, uv_layer, (0.0, -0.039, 0.080), 0.010, segs=8, rings=4, mat_idx=2)
add_box(bm, uv_layer, (0.010, 0.008, 0.026), (0.0, -0.038, 0.062), mat_idx=2)
# Heavy curved iron shackle arch on top
shackle_pts = [
    (-0.044, 0.0, 0.13),
    (-0.044, 0.0, 0.19),
    ( 0.000, 0.0, 0.235),
    ( 0.044, 0.0, 0.19),
    ( 0.044, 0.0, 0.13),
]
add_tube(bm, uv_layer, shackle_pts, 0.014, segs=8, samples=14, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="padlock",
        materials=[
            {"name": "tp_pad_iron",  "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.46, "metallic": 0.86, "tint": [0.24, 0.25, 0.28]},
            {"name": "tp_pad_brass", "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.88, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_pad_hole",  "rgba": [0.06, 0.06, 0.08, 1.0], "roughness": 0.92, "tint": [0.06, 0.06, 0.08]},
        ],
        donor_map={"tp_pad_iron": "iron_forged", "tp_pad_brass": "gold_ornate", "tp_pad_hole": "iron_forged"},
        size_units=26,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
