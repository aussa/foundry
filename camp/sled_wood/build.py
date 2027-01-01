#!/usr/bin/env python3
"""Build Twilight Princess wooden snow runner sled (curved timber runners, iron shoes, slatted bed & pull rope)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Classic wooden snow runner sled: 0.64m wide (X) x 1.32m long (Y) x 0.26m tall (Z)
# 1. Twin curved wooden runners with upturned front tips (-Y)
for sx in (-0.26, 0.26):
    runner_pts = [
        (sx,  0.62, 0.025),
        (sx,  0.10, 0.025),
        (sx, -0.36, 0.028),
        (sx, -0.54, 0.11),
        (sx, -0.62, 0.24),
    ]
    add_tube(bm, uv_layer, runner_pts, (0.022, 0.016), segs=6, samples=12, mat_idx=1)
    # 3 vertical stanchion posts per runner
    for sy in (-0.30, 0.10, 0.50):
        add_box(bm, uv_layer, (0.036, 0.045, 0.16), (sx, sy, 0.11), mat_idx=1)

# 2. Three cross-beams & 5 longitudinal slatted wooden deck planks
for sy in (-0.30, 0.10, 0.50):
    add_box(bm, uv_layer, (0.60, 0.045, 0.032), (0.0, sy, 0.195), mat_idx=1)
for i in range(5):
    px = -0.24 + i * 0.12
    add_box(bm, uv_layer, (0.095, 1.02, 0.022), (px, 0.08, 0.220), mat_idx=0, bevel=0.004)

# Front crossbar connecting the upturned runner tips + pull rope
add_tube(bm, uv_layer, [(-0.28, -0.60, 0.22), (0.28, -0.60, 0.22)], 0.018, segs=7, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(-0.24, -0.60, 0.22), (-0.12, -0.82, 0.08), (0.0, -0.92, 0.02), (0.12, -0.82, 0.08), (0.24, -0.60, 0.22)], 0.010, segs=5, samples=10, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="sled_wood",
        materials=[
            {"name": "tp_sled_slat",   "rgba": [0.64, 0.48, 0.30, 1.0], "roughness": 0.80, "tint": [0.64, 0.48, 0.30]},
            {"name": "tp_sled_runner", "rgba": [0.42, 0.28, 0.17, 1.0], "roughness": 0.84, "tint": [0.42, 0.28, 0.17]},
            {"name": "tp_sled_rope",   "rgba": [0.70, 0.58, 0.36, 1.0], "roughness": 0.88, "tint": [0.70, 0.58, 0.36]},
        ],
        donor_map={
            "tp_sled_slat":   "wood_plank",
            "tp_sled_runner": "wood_dark",
            "tp_sled_rope":   "wood_plank",
        },
        size_units=155,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
