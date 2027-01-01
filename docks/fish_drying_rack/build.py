#!/usr/bin/env python3
"""Build Twilight Princess wooden A-frame fish drying rack (timber A-frames, crossbar & 5 hanging dried fish)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

for sx in (-0.72, 0.72):
    add_tube(bm, uv_layer, [(sx, -0.44, 0.0), (sx, 0.0, 1.36)], [0.036, 0.030], segs=7, samples=3, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.44, 0.0), (sx, 0.0, 1.36)], [0.036, 0.030], segs=7, samples=3, mat_idx=0)
    add_tube(bm, uv_layer, [(sx, -0.26, 0.56), (sx, 0.26, 0.56)], 0.024, segs=6, samples=2, mat_idx=0)

add_tube(bm, uv_layer, [(-0.84, 0.0, 1.24), (0.84, 0.0, 1.24)], 0.030, segs=8, samples=3, mat_idx=0)

for i in range(5):
    fx = -0.52 + i * 0.26
    z_tail = 1.24 - (0.16 + (i % 2) * 0.04)
    add_tube(bm, uv_layer, [(fx, 0.0, 1.25), (fx, 0.0, z_tail)], 0.005, segs=4, samples=2, mat_idx=1)
    body_pts = [(fx, 0.0, z_tail), (fx, 0.0, z_tail - 0.07), (fx, 0.0, z_tail - 0.16), (fx, 0.0, z_tail - 0.26), (fx, 0.0, z_tail - 0.34)]
    radii = [(0.014, 0.008), (0.032, 0.016), (0.048, 0.022), (0.042, 0.020), (0.012, 0.008)]
    add_tube(bm, uv_layer, body_pts, radii, segs=8, samples=8, mat_idx=2 if i % 2 == 0 else 3)
    for dx in (-0.04, 0.04):
        add_tube(bm, uv_layer, [(fx, 0.0, z_tail), (fx + dx, 0.0, z_tail + 0.065)], [0.012, 0.004], segs=4, samples=2, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="fish_drying_rack",
        materials=[
            {"name": "tp_frack_wood",   "rgba": [0.44, 0.31, 0.19, 1.0], "roughness": 0.86, "tint": [0.44, 0.31, 0.19]},
            {"name": "tp_frack_twine",  "rgba": [0.66, 0.54, 0.34, 1.0], "roughness": 0.88, "tint": [0.66, 0.54, 0.34]},
            {"name": "tp_frack_fish",   "rgba": [0.62, 0.68, 0.72, 1.0], "roughness": 0.52, "tint": [0.62, 0.68, 0.72]},
            {"name": "tp_frack_fish_b", "rgba": [0.54, 0.58, 0.56, 1.0], "roughness": 0.55, "tint": [0.54, 0.58, 0.56]},
        ],
        donor_map={
            "tp_frack_wood":   "wood_dark",
            "tp_frack_twine":  "wood_plank",
            "tp_frack_fish":   "ceramic_cream",
            "tp_frack_fish_b": "ceramic_cream",
        },
        size_units=170,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
