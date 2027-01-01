#!/usr/bin/env python3
"""Build Twilight Princess bird nest (hollow woven twig cup with mossy lining & gravity-settled speckled eggs)."""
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

rng = random.Random(42)

outer_prof = [
    (0.085, 0.00),
    (0.135, 0.025),
    (0.165, 0.065),
    (0.170, 0.105),
    (0.155, 0.125),
]
add_hollow_lathe(bm, uv_layer, outer_prof, wall_thickness=0.036, floor_z=0.032, segs=18, mat_idx=0)

for i in range(28):
    a0 = (i / 28.0) * 2.0 * math.pi + rng.uniform(-0.15, 0.15)
    span = rng.uniform(0.7, 1.25)
    z0 = rng.uniform(0.018, 0.115)
    z1 = max(0.015, min(0.135, z0 + rng.uniform(-0.025, 0.030)))
    r_mid = 0.125 + 0.042 * (z0 / 0.12) + rng.uniform(-0.008, 0.014)
    pts = []
    for k in range(5):
        t = k / 4.0
        a = a0 + span * t
        r = r_mid + (0.012 if k in (0, 4) else 0.0) * rng.uniform(0.2, 1.0)
        z = z0 + (z1 - z0) * t + 0.006 * math.sin(t * math.pi)
        pts.append((r * math.cos(a), r * math.sin(a), z))
    add_tube(bm, uv_layer, pts, rng.uniform(0.0055, 0.0095), segs=5, samples=6, mat_idx=i % 2)

# 4 speckled pale-blue bird eggs resting directly on the nest floor (z = 0.032)
egg_placements = [
    (-0.030,  0.022, 0.026),
    ( 0.028,  0.020, 0.025),
    (-0.004, -0.028, 0.026),
    ( 0.034, -0.024, 0.024),
]
for cx, cy, r in egg_placements:
    add_sphere(bm, uv_layer, (cx, cy, 0.032 + r * 0.88), r, segs=10, rings=6, scale=(1.26, 0.94, 0.88), mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="bird_nest",
        materials=[
            {"name": "tp_nest_twigs", "rgba": [0.48, 0.34, 0.20, 1.0], "roughness": 0.90, "tint": [0.48, 0.34, 0.20]},
            {"name": "tp_nest_twigs_lt", "rgba": [0.64, 0.48, 0.28, 1.0], "roughness": 0.88, "tint": [0.64, 0.48, 0.28]},
            {"name": "tp_nest_moss", "rgba": [0.46, 0.52, 0.28, 1.0], "roughness": 0.92, "tint": [0.46, 0.52, 0.28]},
            {"name": "tp_nest_egg", "rgba": [0.78, 0.88, 0.86, 1.0], "roughness": 0.35, "tint": [0.78, 0.88, 0.86]},
        ],
        donor_map={
            "tp_nest_twigs": "wood_dark",
            "tp_nest_twigs_lt": "wood_plank",
            "tp_nest_moss": "foliage_green",
            "tp_nest_egg": "ceramic_cream",
        },
        size_units=40,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
