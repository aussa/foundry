#!/usr/bin/env python3
"""Build Twilight Princess cut forest tree stump (flared buttress roots, rough bark, ring-grained top & moss)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

segs = 18
levels = [(0.00, 0.44, 0.08), (0.12, 0.36, 0.05), (0.28, 0.30, 0.02), (0.48, 0.29, 0.015)]
rings = []
for z, rb, fl in levels:
    rings.append([
        bm.verts.new(((rb + fl * max(0.0, math.sin(2 * math.pi * j / segs * 5.0))) * math.cos(2 * math.pi * j / segs),
                      (rb + fl * max(0.0, math.sin(2 * math.pi * j / segs * 5.0))) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=2.5)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1, flip=False)

# 5 spreading surface roots
for i in range(5):
    a = (i / 5.0) * 2.0 * math.pi + 0.3
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.26 * ca, 0.26 * sa, 0.16), (0.46 * ca, 0.46 * sa, 0.06), (0.64 * ca, 0.64 * sa, 0.01)], [0.085, 0.055, 0.015], segs=7, samples=6, mat_idx=0)

# Base moss cushions
add_sphere(bm, uv_layer, (-0.28, -0.22, 0.08), 0.11, segs=7, rings=4, scale=(1.2, 0.9, 0.5), mat_idx=2)
add_sphere(bm, uv_layer, ( 0.26,  0.20, 0.07), 0.09, segs=7, rings=4, scale=(1.1, 0.8, 0.5), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="tree_stump",
        materials=[
            {"name": "tp_stmp_bark", "rgba": [0.38, 0.27, 0.17, 1.0], "roughness": 0.90, "tint": [0.38, 0.27, 0.17]},
            {"name": "tp_stmp_top",  "rgba": [0.76, 0.62, 0.42, 1.0], "roughness": 0.78, "tint": [0.76, 0.62, 0.42]},
            {"name": "tp_stmp_moss", "rgba": [0.32, 0.48, 0.22, 1.0], "roughness": 0.92, "tint": [0.32, 0.48, 0.22]},
        ],
        donor_map={"tp_stmp_bark": "wood_dark", "tp_stmp_top": "wood_plank", "tp_stmp_moss": "foliage_green"},
        size_units=125,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
