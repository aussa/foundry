#!/usr/bin/env python3
"""Build Twilight Princess shepherd's-crook iron lantern stake (forged iron hook post with hanging warm camp lantern)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Forged-iron shepherd's-crook lantern stake (1.48m tall) with a hanging camp lantern
# 1. Curved forged-iron stake shaft + shepherd's-crook top hook + ground step-bar
stake_pts = [
    (0.0, 0.0, 0.0),
    (0.0, 0.0, 1.18),
    (0.0, -0.04, 1.38),
    (0.0, -0.14, 1.46),
    (0.0, -0.24, 1.42),
    (0.0, -0.26, 1.32),
]
add_tube(bm, uv_layer, stake_pts, [0.018, 0.015, 0.014, 0.013, 0.012, 0.010], segs=8, samples=16, mat_idx=0)
# Foot-step crossbar near base for pushing stake into earth
add_tube(bm, uv_layer, [(-0.08, 0.0, 0.16), (0.08, 0.0, 0.16)], 0.012, segs=6, samples=2, mat_idx=0)

# 2. Hanging camp lantern suspended from hook tip at (0.0, -0.25, 1.32)
ly = -0.25
# Bail ring & lantern cap/base
add_tube(bm, uv_layer, [(0.0, ly, 1.33), (0.0, ly, 1.24)], 0.006, segs=5, samples=2, mat_idx=0)
add_lathe(bm, uv_layer, [(0.095, 1.18), (0.070, 1.23), (0.024, 1.25), (0.002, 1.25)], segs=12, center=(0.0, ly, 0.0), mat_idx=0)
add_lathe(bm, uv_layer, [(0.002, 0.94), (0.082, 0.94), (0.090, 0.98), (0.082, 1.00)], segs=12, center=(0.0, ly, 0.0), mat_idx=0)

# Warm glowing glass globe + 4 iron cage bars
add_lathe(bm, uv_layer, [(0.068, 1.00), (0.078, 1.09), (0.068, 1.18)], segs=12, center=(0.0, ly, 0.0), mat_idx=1)
for k in range(4):
    a = k * math.pi * 0.5 + math.pi * 0.25
    add_tube(bm, uv_layer, [(0.084 * math.cos(a), ly + 0.084 * math.sin(a), 0.99), (0.084 * math.cos(a), ly + 0.084 * math.sin(a), 1.19)], 0.007, segs=5, samples=2, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="lantern_stake",
        materials=[
            {"name": "tp_lstk_iron",  "rgba": [0.22, 0.23, 0.26, 1.0], "roughness": 0.45, "metallic": 0.86, "tint": [0.22, 0.23, 0.26]},
            {"name": "tp_lstk_glass", "rgba": [0.98, 0.82, 0.42, 1.0], "roughness": 0.20, "alpha": 0.72, "tint": [0.98, 0.82, 0.42]},
        ],
        donor_map={
            "tp_lstk_iron":  "iron_forged",
            "tp_lstk_glass": "glass_smooth",
        },
        size_units=150,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
