#!/usr/bin/env python3
"""Build Twilight Princess slatted wooden crab/lobster trap (arched timber ribs, slats, rope bridle & float buoy)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

for sy in (-0.23, 0.23):
    add_box(bm, uv_layer, (0.76, 0.045, 0.028), (0.0, sy, 0.014), mat_idx=0)
for i in range(6):
    add_box(bm, uv_layer, (0.055, 0.50, 0.022), (-0.34 + i * 0.136, 0.0, 0.025), mat_idx=1)

for sx in (-0.34, 0.0, 0.34):
    arch_pts = [(sx, -0.24 * math.cos((k / 8.0) * math.pi), 0.028 + 0.34 * math.sin((k / 8.0) * math.pi)) for k in range(9)]
    add_tube(bm, uv_layer, arch_pts, 0.016, segs=6, samples=10, mat_idx=0)

for k in range(1, 8):
    a = (k / 8.0) * math.pi
    add_box(bm, uv_layer, (0.76, 0.032, 0.016), (0.0, -0.252 * math.cos(a), 0.028 + 0.352 * math.sin(a)), mat_idx=1)

add_tube(bm, uv_layer, [(-0.34, 0.0, 0.37), (0.0, 0.0, 0.48), (0.34, 0.0, 0.37)], 0.010, segs=6, samples=8, mat_idx=2)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.48), (0.28, -0.24, 0.24), (0.48, -0.30, 0.05)], 0.009, segs=5, samples=8, mat_idx=2)
add_sphere(bm, uv_layer, (0.54, -0.32, 0.065), 0.065, segs=10, rings=6, scale=(1.35, 1.0, 1.0), mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="crab_trap",
        materials=[
            {"name": "tp_crab_rib",  "rgba": [0.40, 0.28, 0.17, 1.0], "roughness": 0.86, "tint": [0.40, 0.28, 0.17]},
            {"name": "tp_crab_slat", "rgba": [0.60, 0.46, 0.29, 1.0], "roughness": 0.84, "tint": [0.60, 0.46, 0.29]},
            {"name": "tp_crab_rope", "rgba": [0.68, 0.56, 0.35, 1.0], "roughness": 0.88, "tint": [0.68, 0.56, 0.35]},
            {"name": "tp_crab_buoy", "rgba": [0.76, 0.24, 0.18, 1.0], "roughness": 0.72, "tint": [0.76, 0.24, 0.18]},
        ],
        donor_map={
            "tp_crab_rib":  "wood_dark",
            "tp_crab_slat": "wood_plank",
            "tp_crab_rope": "wood_plank",
            "tp_crab_buoy": "ceramic_cream",
        },
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
