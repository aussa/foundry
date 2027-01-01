#!/usr/bin/env python3
"""Build Twilight Princess detailed trimmed castle garden hedge (stone curb, sculpted multi-cluster foliage & blossom buds)."""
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

rng = random.Random(62)

# 1. Carved stone garden curb base with stepped coping & end pilasters
add_box(bm, uv_layer, (2.04, 0.78, 0.12), (0.0, 0.0, 0.06), mat_idx=2, bevel=0.015)
add_box(bm, uv_layer, (1.98, 0.70, 0.08), (0.0, 0.0, 0.14), mat_idx=2, bevel=0.010)

# 2. Inner trimmed hedge core
add_box(bm, uv_layer, (1.88, 0.58, 0.90), (0.0, 0.0, 0.62), mat_idx=0, bevel=0.07)

# 3. Dense overlapping 3D leafy foliage clusters blanketing the top, front, back & ends
for ix in range(9):
    sx = -0.84 + ix * 0.21
    # Top row clusters
    add_sphere(bm, uv_layer, (sx, rng.uniform(-0.08, 0.08), 1.04 + rng.uniform(-0.03, 0.04)), rng.uniform(0.16, 0.21), segs=8, rings=5, scale=(1.1, 1.25, 0.72), mat_idx=ix % 2)
    # Front & back mid/upper/lower foliage tufts
    for sy in (-0.28, 0.28):
        for sz in (0.36, 0.66, 0.92):
            add_sphere(bm, uv_layer, (sx + rng.uniform(-0.05, 0.05), sy, sz + rng.uniform(-0.04, 0.04)), rng.uniform(0.13, 0.17), segs=7, rings=4, scale=(1.1, 0.65, 1.0), mat_idx=rng.choice([0, 1]))

# 4. Small garden blossom buds scattered across the lush foliage
for _ in range(18):
    bx = rng.uniform(-0.88, 0.88)
    by = rng.choice([-0.34, 0.34]) if rng.random() > 0.35 else rng.uniform(-0.22, 0.22)
    bz = 1.12 if abs(by) < 0.25 else rng.uniform(0.40, 0.98)
    add_sphere(bm, uv_layer, (bx, by, bz), 0.026, segs=6, rings=3, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="hedge_section",
        materials=[
            {"name": "tp_hedg_leaf",   "rgba": [0.22, 0.44, 0.16, 1.0], "roughness": 0.88, "tint": [0.22, 0.44, 0.16]},
            {"name": "tp_hedg_light",  "rgba": [0.32, 0.56, 0.22, 1.0], "roughness": 0.86, "tint": [0.32, 0.56, 0.22]},
            {"name": "tp_hedg_stone",  "rgba": [0.52, 0.50, 0.47, 1.0], "roughness": 0.90, "tint": [0.52, 0.50, 0.47]},
            {"name": "tp_hedg_flower", "rgba": [0.92, 0.86, 0.68, 1.0], "roughness": 0.70, "tint": [0.92, 0.86, 0.68]},
        ],
        donor_map={"tp_hedg_leaf": "foliage_green", "tp_hedg_light": "foliage_green", "tp_hedg_stone": "stone_dark", "tp_hedg_flower": "ceramic_cream"},
        size_units=208,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
