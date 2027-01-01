#!/usr/bin/env python3
"""Build Twilight Princess rope-wrapped dock mooring post (weathered timber bollard, iron bands & coiled hemp rope)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# 1. Heavy weathered octagonal/cylindrical timber bollard (z = 0 to 0.92m)
post_prof = [
    (0.165, 0.00), (0.158, 0.12), (0.148, 0.56), (0.154, 0.78),
    (0.172, 0.84), (0.168, 0.90), (0.120, 0.93), (0.002, 0.94),
]
add_lathe(bm, uv_layer, post_prof, segs=14, mat_idx=0)

# 2. Forged-iron reinforcement bands around base and crown
add_lathe(bm, uv_layer, [(0.164, 0.06), (0.164, 0.12)], segs=14, mat_idx=1, cap_bot=False, cap_top=False)
add_lathe(bm, uv_layer, [(0.176, 0.835), (0.174, 0.895)], segs=14, mat_idx=1, cap_bot=False, cap_top=False)

# 3. Thick multi-turn hemp mooring rope wrapped tightly around the mid-shaft (5 helical turns)
rope_pts = []
n_turns = 4.5
steps = 64
for i in range(steps + 1):
    t = i / steps
    ang = t * n_turns * 2.0 * math.pi
    z = 0.34 + t * 0.28
    r = 0.170
    rope_pts.append((r * math.cos(ang), r * math.sin(ang), z))
add_tube(bm, uv_layer, rope_pts, 0.024, segs=7, samples=steps, mat_idx=2)

# Trailing rope end dropping down to a neat coil resting on the dock at z = 0.024
drop_pts = [
    (0.170, 0.0, 0.34),
    (0.22, -0.08, 0.18),
    (0.24, -0.18, 0.04),
    (0.18, -0.28, 0.024),
    (0.05, -0.32, 0.024),
    (-0.10, -0.26, 0.024),
    (-0.14, -0.16, 0.024),
]
add_tube(bm, uv_layer, drop_pts, 0.022, segs=7, samples=16, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="mooring_post",
        materials=[
            {"name": "tp_moor_wood", "rgba": [0.40, 0.29, 0.19, 1.0], "roughness": 0.88, "tint": [0.40, 0.29, 0.19]},
            {"name": "tp_moor_iron", "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.45, "metallic": 0.85, "tint": [0.26, 0.27, 0.30]},
            {"name": "tp_moor_rope", "rgba": [0.70, 0.58, 0.36, 1.0], "roughness": 0.88, "tint": [0.70, 0.58, 0.36]},
        ],
        donor_map={
            "tp_moor_wood": "wood_dark",
            "tp_moor_iron": "iron_forged",
            "tp_moor_rope": "wood_plank",
        },
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
