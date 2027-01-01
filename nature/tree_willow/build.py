#!/usr/bin/env python3
"""Build Twilight Princess weeping willow tree (flared gnarled trunk, 7 spreading boughs, lush layered canopy & 32 cascading curtains)."""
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

rng = random.Random(101)

# 1. Gnarled flared willow trunk + buttress roots (z = 0..2.2m)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.0), (0.06, -0.04, 0.8), (-0.04, 0.04, 1.6), (0.0, 0.0, 2.2)], [0.38, 0.25, 0.21, 0.17], segs=10, samples=8, mat_idx=0)
for i in range(5):
    a = (i / 5.0) * 2.0 * math.pi
    add_tube(bm, uv_layer, [(0.22 * math.cos(a), 0.22 * math.sin(a), 0.25), (0.58 * math.cos(a), 0.58 * math.sin(a), 0.0)], [0.10, 0.025], segs=6, samples=4, mat_idx=0)

# 2. 7 spreading boughs with lush overlapping foliage domes & 32 cascading weeping-willow vine curtains
for i in range(7):
    a = (i / 7.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    bx, by, bz = 1.15 * ca, 1.15 * sa, 2.95 + (i % 2) * 0.28
    add_tube(bm, uv_layer, [(0.0, 0.0, 2.05), (0.58 * ca, 0.58 * sa, 2.68), (bx, by, bz)], [0.13, 0.085, 0.045], segs=7, samples=6, mat_idx=0)
    # Two layered foliage canopy clusters per bough
    add_sphere(bm, uv_layer, (bx, by, bz + 0.18), 0.72, segs=10, rings=6, scale=(1.15, 1.15, 0.72), mat_idx=1)
    add_sphere(bm, uv_layer, (bx * 0.65, by * 0.65, bz + 0.42), 0.62, segs=9, rings=5, scale=(1.1, 1.1, 0.75), mat_idx=2)

# Central lush crown canopy
add_sphere(bm, uv_layer, (0.0, 0.0, 3.45), 0.96, segs=12, rings=7, scale=(1.15, 1.15, 0.75), mat_idx=1)

# 32 cascading weeping willow foliage curtains draped in two radial rings
for i in range(32):
    a = (i / 32.0) * 2.0 * math.pi + rng.uniform(-0.06, 0.06)
    outer = i % 2 == 0
    r = rng.uniform(1.25, 1.55) if outer else rng.uniform(0.85, 1.15)
    z_top = rng.uniform(2.85, 3.25) if outer else rng.uniform(2.95, 3.35)
    z_bot = rng.uniform(0.45, 1.15) if outer else rng.uniform(0.75, 1.35)
    ca, sa = math.cos(a), math.sin(a)
    sway = rng.uniform(-0.08, 0.08)
    pts = [
        (r * ca, r * sa, z_top),
        ((r + 0.10) * ca + sway, (r + 0.10) * sa, 0.5 * (z_top + z_bot)),
        ((r + 0.14) * ca + sway * 1.5, (r + 0.14) * sa, z_bot),
    ]
    add_tube(bm, uv_layer, pts, [(0.045, 0.095), (0.035, 0.075), (0.008, 0.018)], segs=5, samples=6, mat_idx=2 if i % 3 else 1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="tree_willow",
        materials=[
            {"name": "tp_wil_bark", "rgba": [0.36, 0.28, 0.19, 1.0], "roughness": 0.92, "tint": [0.36, 0.28, 0.19]},
            {"name": "tp_wil_leaf", "rgba": [0.30, 0.52, 0.22, 1.0], "roughness": 0.84, "tint": [0.30, 0.52, 0.22]},
            {"name": "tp_wil_vine", "rgba": [0.42, 0.64, 0.28, 1.0], "roughness": 0.86, "tint": [0.42, 0.64, 0.28]},
        ],
        donor_map={"tp_wil_bark": "wood_dark", "tp_wil_leaf": "foliage_green", "tp_wil_vine": "foliage_green"},
        size_units=410,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
