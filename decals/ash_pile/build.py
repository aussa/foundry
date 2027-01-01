#!/usr/bin/env python3
"""Build Twilight Princess burnt campfire ash pile (powdery pale-grey ash drift, soot center, charred logs & embers)."""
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

rng = random.Random(39)

# 1. Irregular powdery pale-grey ash drift spreading thinly on the ground
segs = 20
levels = [(0.00, 0.52), (0.018, 0.44), (0.045, 0.28), (0.068, 0.12), (0.078, 0.02)]
rings = []
for il, (z, rb) in enumerate(levels):
    rings.append([
        bm.verts.new((rb * (1.0 + 0.14 * math.sin(2 * math.pi * j / segs * 3.0 + il)) * math.cos(2 * math.pi * j / segs),
                      rb * (1.0 + 0.14 * math.cos(2 * math.pi * j / segs * 4.0)) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, lambda i: 0 if i < 2 else 1, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1, flip=False)

# 2. Five half-burned charred wood stubs radiating into the ash center
for ang in (0.15, 1.25, 2.35, 3.65, 4.95):
    ca, sa = math.cos(ang), math.sin(ang)
    add_tube(bm, uv_layer, [(0.06 * ca, 0.06 * sa, 0.055), (0.32 * ca, 0.32 * sa, 0.025)], [0.022, 0.032], segs=6, samples=3, mat_idx=2)

# 3. Scattered charcoal chunks & small ash clumps
for _ in range(16):
    a = rng.uniform(0, 2.0 * math.pi)
    r = rng.uniform(0.05, 0.42)
    add_sphere(bm, uv_layer, (r * math.cos(a), r * math.sin(a), rng.uniform(0.02, 0.06)), rng.uniform(0.018, 0.036), segs=6, rings=3, scale=(1.3, 0.9, 0.5), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="ash_pile",
        materials=[
            {"name": "tp_ash_pale", "rgba": [0.68, 0.67, 0.65, 1.0], "roughness": 0.98, "tint": [0.68, 0.67, 0.65]},
            {"name": "tp_ash_soot", "rgba": [0.34, 0.34, 0.33, 1.0], "roughness": 0.98, "tint": [0.34, 0.34, 0.33]},
            {"name": "tp_ash_char", "rgba": [0.12, 0.11, 0.10, 1.0], "roughness": 0.96, "tint": [0.12, 0.11, 0.10]},
        ],
        donor_map={"tp_ash_pale": "ceramic_cream", "tp_ash_soot": "ceramic_cream", "tp_ash_char": "wood_dark"},
        size_units=105,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
