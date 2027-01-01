#!/usr/bin/env python3
"""Build Twilight Princess curved hunting horn (swept ivory/bone horn with brass mouthpiece, trim rings & flared bell)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Curved hunting horn lying flat on the ground (0.42m span)
pts = [
    (-0.18, -0.06, 0.025),
    (-0.10,  0.04, 0.032),
    ( 0.02,  0.08, 0.042),
    ( 0.14,  0.02, 0.056),
    ( 0.20, -0.08, 0.070),
]
add_tube(bm, uv_layer, pts, [0.014, 0.022, 0.032, 0.048, 0.068], segs=12, samples=14, mat_idx=0)
# Brass mouthpiece & decorative brass bands
add_sphere(bm, uv_layer, (-0.19, -0.07, 0.025), 0.018, segs=8, rings=4, mat_idx=1)
add_sphere(bm, uv_layer, ( 0.02,  0.08, 0.042), 0.036, segs=10, rings=4, mat_idx=1)
add_sphere(bm, uv_layer, ( 0.20, -0.08, 0.070), 0.070, segs=12, rings=4, scale=(0.4, 1.0, 1.0), mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="horn",
        materials=[
            {"name": "tp_horn_ivory", "rgba": [0.88, 0.82, 0.66, 1.0], "roughness": 0.45, "tint": [0.88, 0.82, 0.66]},
            {"name": "tp_horn_brass", "rgba": [0.86, 0.68, 0.26, 1.0], "roughness": 0.28, "metallic": 0.90, "tint": [0.86, 0.68, 0.26]},
        ],
        donor_map={"tp_horn_ivory": "ceramic_cream", "tp_horn_brass": "gold_ornate"},
        size_units=45,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
