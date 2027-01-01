#!/usr/bin/env python3
"""Build Twilight Princess suspended iron prisoner cage (hollow barred cylinder, wooden floor & hanging iron chain)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Suspended cylindrical iron prisoner gibbet cage (0.86m diameter x 1.85m tall including hanging chain)
# 1. Bottom wooden plank floor + heavy iron base hoop (z = 0..0.06)
add_lathe(bm, uv_layer, [(0.42, 0.00), (0.42, 0.045), (0.002, 0.045)], segs=16, mat_idx=1)
for hz in (0.03, 0.62, 1.22):
    pts = [(0.43 * math.cos(2 * math.pi * j / 16), 0.43 * math.sin(2 * math.pi * j / 16), hz) for j in range(17)]
    add_tube(bm, uv_layer, pts, 0.020, segs=6, samples=16, mat_idx=0)

# 2. Twelve vertical iron cage bars rising from base hoop to top dome
for i in range(12):
    a = (i / 12.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [
        (0.42 * ca, 0.42 * sa, 0.03),
        (0.42 * ca, 0.42 * sa, 1.22),
        (0.24 * ca, 0.24 * sa, 1.44),
        (0.00, 0.00, 1.54),
    ], 0.014, segs=6, samples=8, mat_idx=0)

# 3. Top iron suspension boss + continuous hanging chain (z = 1.54..2.05)
add_sphere(bm, uv_layer, (0.0, 0.0, 1.55), 0.048, segs=8, rings=5, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, 0.0, 1.55), (0.0, 0.0, 2.05)], 0.010, segs=5, samples=2, mat_idx=0)
for k in range(10):
    cz = 1.60 + k * 0.046
    add_sphere(bm, uv_layer, (0.0, 0.0, cz), 0.018, segs=6, rings=4, scale=(0.65, 1.0, 1.5) if k % 2 == 0 else (1.0, 0.65, 1.5), mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="cage_hanging",
        materials=[
            {"name": "tp_cage_iron", "rgba": [0.22, 0.23, 0.26, 1.0], "roughness": 0.48, "metallic": 0.85, "tint": [0.22, 0.23, 0.26]},
            {"name": "tp_cage_wood", "rgba": [0.38, 0.26, 0.16, 1.0], "roughness": 0.88, "tint": [0.38, 0.26, 0.16]},
        ],
        donor_map={
            "tp_cage_iron": "iron_forged",
            "tp_cage_wood": "wood_dark",
        },
        size_units=205,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
