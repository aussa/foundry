#!/usr/bin/env python3
"""Build Twilight Princess dungeon masonry rubble pile (mound of broken ashlar blocks, stone chunks & dust)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import random
import bmesh

rng = random.Random(55)

# 1. Base gravel/dust mound (1.40m wide x 0.48m tall)
segs = 16
levels = [(0.00, 0.72), (0.12, 0.62), (0.28, 0.42), (0.42, 0.18), (0.48, 0.04)]
rings = []
for il, (z, r_base) in enumerate(levels):
    rings.append([
        bm.verts.new((r_base * (1.0 + 0.10 * math.sin(2 * math.pi * j / segs * 3.0 + il)) * math.cos(2 * math.pi * j / segs),
                      r_base * (1.0 + 0.10 * math.sin(2 * math.pi * j / segs * 3.0 + il)) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, 1, u_fn=2.5)
cap_ring(bm, uv_layer, rings[0], 1, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1, flip=False)

# 2. 14 broken cut-stone ashlar blocks & jagged masonry chunks tumbled naturally across the mound
blocks = [
    (-0.22, -0.18, 0.24, 0.36, 0.22, 0.18, 0.3, 0),
    ( 0.24, -0.12, 0.22, 0.32, 0.24, 0.16, -0.5, 1),
    ( 0.02,  0.22, 0.26, 0.38, 0.20, 0.18, 0.9, 0),
    (-0.04, -0.02, 0.46, 0.30, 0.22, 0.16, -0.2, 0),
    (-0.46,  0.08, 0.12, 0.28, 0.20, 0.14, 0.6, 1),
    ( 0.44,  0.18, 0.10, 0.26, 0.18, 0.14, -0.8, 0),
    (-0.14, -0.46, 0.09, 0.24, 0.18, 0.12, 0.4, 1),
    ( 0.28, -0.40, 0.08, 0.22, 0.16, 0.12, -0.3, 0),
]
for cx, cy, cz, sx, sy, sz, rz, mat in blocks:
    add_box(bm, uv_layer, (sx, sy, sz), (cx, cy, cz), rot_z=rz, mat_idx=mat, bevel=0.018)

# 12 smaller angular rock chunks scattered around the perimeter
for _ in range(12):
    a = rng.uniform(0, 2.0 * math.pi)
    r = rng.uniform(0.35, 0.78)
    rad = rng.uniform(0.05, 0.10)
    add_sphere(bm, uv_layer, (r * math.cos(a), r * math.sin(a), rad * 0.6), rad, segs=6, rings=4, scale=(1.2, 0.85, 0.65), mat_idx=rng.choice([0, 1]))

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="rubble_pile",
        materials=[
            {"name": "tp_rub_stone", "rgba": [0.50, 0.48, 0.45, 1.0], "roughness": 0.90, "tint": [0.50, 0.48, 0.45]},
            {"name": "tp_rub_dark",  "rgba": [0.38, 0.37, 0.35, 1.0], "roughness": 0.92, "tint": [0.38, 0.37, 0.35]},
        ],
        donor_map={
            "tp_rub_stone": "stone_dark",
            "tp_rub_dark":  "stone_dark",
        },
        size_units=150,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
