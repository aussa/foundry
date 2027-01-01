#!/usr/bin/env python3
"""Build Twilight Princess camp cooking tripod (3 forged-iron legs, hanging chain, hollow stew pot & stone fire ring)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# 1. Ring of 9 campfire stones + charred crossed firewood logs at z = 0..0.12
for i in range(9):
    a = (i / 9.0) * 2.0 * math.pi
    add_sphere(bm, uv_layer, (0.38 * math.cos(a), 0.38 * math.sin(a), 0.055), 0.075, segs=7, rings=4, scale=(1.15, 0.95, 0.72), mat_idx=2)

for ang in (0.3, 1.4, 2.5):
    ca, sa = math.cos(ang), math.sin(ang)
    add_tube(bm, uv_layer, [(-0.24 * ca, -0.24 * sa, 0.04), (0.24 * ca, 0.24 * sa, 0.07)], 0.036, segs=7, samples=2, mat_idx=3)

# 2. Three forged-iron tripod legs converging at an apex ring at z = 1.18m
for i in range(3):
    a = math.radians(30 + 120 * i)
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.52 * ca, 0.52 * sa, 0.0), (0.0, 0.0, 1.18), (-0.04 * ca, -0.04 * sa, 1.26)], 0.018, segs=7, samples=4, mat_idx=0)
add_sphere(bm, uv_layer, (0.0, 0.0, 1.18), 0.036, segs=8, rings=4, mat_idx=0)

# 3. Continuous iron hanging chain (11 tightly interlocking links) + S-hook clasping the cauldron bail handle at z = 0.76
for k in range(11):
    cz = 1.15 - k * 0.038
    add_sphere(bm, uv_layer, (0.0, 0.0, cz), 0.015, segs=6, rings=4, scale=(0.65, 1.0, 1.55) if k % 2 == 0 else (1.0, 0.65, 1.55), mat_idx=0)
# Solid iron rod core inside chain so links never appear disconnected from any angle
add_tube(bm, uv_layer, [(0.0, 0.0, 1.18), (0.0, 0.0, 0.75)], 0.006, segs=5, samples=2, mat_idx=0)

pot_prof = [(0.11, 0.34), (0.19, 0.40), (0.21, 0.50), (0.17, 0.59), (0.19, 0.62)]
add_hollow_lathe(bm, uv_layer, pot_prof, wall_thickness=0.018, floor_z=0.37, segs=16, mat_idx=0)
# Bail handle arch connecting pot rim to chain hook at z = 0.78
add_tube(bm, uv_layer, [(-0.18, 0.0, 0.60), (-0.12, 0.0, 0.73), (0.0, 0.0, 0.77), (0.12, 0.0, 0.73), (0.18, 0.0, 0.60)], 0.010, segs=6, samples=10, mat_idx=0)
# Simmering stew surface inside the hollow pot
add_lathe(bm, uv_layer, [(0.002, 0.54), (0.175, 0.54)], segs=14, mat_idx=1, cap_bot=False, cap_top=True)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="cooking_tripod",
        materials=[
            {"name": "tp_trip_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.48, "metallic": 0.85, "tint": [0.22, 0.23, 0.25]},
            {"name": "tp_trip_stew",  "rgba": [0.68, 0.36, 0.14, 1.0], "roughness": 0.35, "tint": [0.68, 0.36, 0.14]},
            {"name": "tp_trip_stone", "rgba": [0.46, 0.44, 0.42, 1.0], "roughness": 0.90, "tint": [0.46, 0.44, 0.42]},
            {"name": "tp_trip_wood",  "rgba": [0.30, 0.20, 0.13, 1.0], "roughness": 0.92, "tint": [0.30, 0.20, 0.13]},
        ],
        donor_map={
            "tp_trip_iron":  "iron_forged",
            "tp_trip_stew":  "crust_golden",
            "tp_trip_stone": "stone_dark",
            "tp_trip_wood":  "wood_dark",
        },
        size_units=130,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
