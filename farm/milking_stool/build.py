#!/usr/bin/env python3
"""Build Twilight Princess Ordon milking stool (thick round wooden seat, 3 splayed turned legs & rung stretchers)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

seat_prof = [
    (0.162, 0.330), (0.175, 0.342), (0.175, 0.372),
    (0.162, 0.384), (0.060, 0.386), (0.001, 0.386),
]
add_lathe(bm, uv_layer, seat_prof, segs=20, mat_idx=0)

leg_top_r, leg_bot_r = 0.105, 0.165
leg_mid_pts = []
for i in range(3):
    ang = math.radians(30 + 120 * i)
    ca, sa = math.cos(ang), math.sin(ang)
    p_bot = (leg_bot_r * ca, leg_bot_r * sa, 0.0)
    p_mid = ((leg_bot_r * 0.65 + leg_top_r * 0.35) * ca, (leg_bot_r * 0.65 + leg_top_r * 0.35) * sa, 0.12)
    p_top = (leg_top_r * ca, leg_top_r * sa, 0.34)
    add_tube(bm, uv_layer, [p_bot, p_mid, p_top], [0.017, 0.021, 0.023], segs=10, samples=8, mat_idx=1)
    leg_mid_pts.append(p_mid)

for i in range(3):
    add_tube(bm, uv_layer, [leg_mid_pts[i], leg_mid_pts[(i + 1) % 3]], 0.012, segs=8, samples=4, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="milking_stool",
        materials=[
            {"name": "tp_stool_seat", "rgba": [0.68, 0.50, 0.30, 1.0], "roughness": 0.72, "tint": [0.68, 0.50, 0.30]},
            {"name": "tp_stool_legs", "rgba": [0.50, 0.35, 0.21, 1.0], "roughness": 0.78, "tint": [0.50, 0.35, 0.21]},
        ],
        donor_map={
            "tp_stool_seat": "wood_plank",
            "tp_stool_legs": "wood_dark",
        },
        size_units=45,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
