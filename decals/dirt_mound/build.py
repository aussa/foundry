#!/usr/bin/env python3
"""Build Twilight Princess freshly dug dirt mound (lumpy dark-earth pile with scattered clods & pebbles)."""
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

rng = random.Random(66)
segs = 18
levels = [(0.00, 0.56), (0.08, 0.48), (0.18, 0.34), (0.28, 0.16), (0.33, 0.03)]
rings = []
for il, (z, rb) in enumerate(levels):
    rings.append([
        bm.verts.new((rb * (1.0 + 0.09 * math.sin(2 * math.pi * j / segs * 4.0 + il)) * math.cos(2 * math.pi * j / segs),
                      rb * (1.0 + 0.09 * math.cos(2 * math.pi * j / segs * 3.0)) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=2.5)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0, flip=False)

for _ in range(14):
    a = rng.uniform(0, 2.0 * math.pi)
    r = rng.uniform(0.32, 0.62)
    rad = rng.uniform(0.025, 0.055)
    add_sphere(bm, uv_layer, (r * math.cos(a), r * math.sin(a), rad * 0.5), rad, segs=6, rings=4, scale=(1.2, 0.9, 0.65), mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="dirt_mound",
        materials=[
            {"name": "tp_dirt_soil", "rgba": [0.34, 0.24, 0.16, 1.0], "roughness": 0.95, "tint": [0.34, 0.24, 0.16]},
            {"name": "tp_dirt_clod", "rgba": [0.46, 0.36, 0.26, 1.0], "roughness": 0.94, "tint": [0.46, 0.36, 0.26]},
        ],
        donor_map={"tp_dirt_soil": "stone_dark", "tp_dirt_clod": "stone_dark"},
        size_units=125,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
