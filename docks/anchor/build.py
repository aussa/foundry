#!/usr/bin/env python3
"""Build Twilight Princess heavy forged-iron ship anchor (shank, wooden stock, curved flukes, palms & shackle ring)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Classic heavy ship anchor standing upright (1.38m tall, crown at z = 0.05)
# 1. Central forged-iron shank (tapers slightly toward top)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.08), (0.0, 0.0, 1.16)], [0.054, 0.036], segs=10, samples=4, mat_idx=0)
# Crown boss at bottom
add_sphere(bm, uv_layer, (0.0, 0.0, 0.08), 0.068, segs=10, rings=6, mat_idx=0)

# 2. Curved twin arms & pointed triangular fluke palms sweeping up on ±X
for side in (-1.0, 1.0):
    arm_pts = [
        (0.0, 0.0, 0.08),
        (side * 0.22, 0.0, 0.11),
        (side * 0.40, 0.0, 0.26),
        (side * 0.48, 0.0, 0.44),
    ]
    add_tube(bm, uv_layer, arm_pts, [0.048, 0.044, 0.038, 0.022], segs=8, samples=10, mat_idx=0)
    # Pointed triangular iron fluke palm mounted near arm tip
    palm_pts = [
        (side * 0.36, 0.0, 0.24),
        (side * 0.45, 0.0, 0.38),
        (side * 0.51, 0.0, 0.50),
    ]
    add_tube(bm, uv_layer, palm_pts, [(0.014, 0.020), (0.018, 0.088), (0.005, 0.008)], segs=6, samples=4, mat_idx=0)

# 3. Heavy timber cross-stock perpendicular to the arms (along Y) near the top (z = 1.02)
add_box(bm, uv_layer, (0.11, 0.86, 0.11), (0.0, 0.0, 1.02), mat_idx=1, bevel=0.012)
# 4 iron hoop bands binding the wooden stock
for sy in (-0.34, -0.12, 0.12, 0.34):
    add_box(bm, uv_layer, (0.122, 0.038, 0.122), (0.0, sy, 1.02), mat_idx=0, bevel=0.004)

# 4. Large forged-iron mooring ring at the top of the shank
ring_pts = [(0.115 * math.cos(2 * math.pi * j / 16), 0.0, 1.24 + 0.115 * math.sin(2 * math.pi * j / 16)) for j in range(17)]
add_tube(bm, uv_layer, ring_pts, 0.020, segs=8, samples=16, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="anchor",
        materials=[
            {"name": "tp_anch_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.48, "metallic": 0.86, "tint": [0.24, 0.25, 0.28]},
            {"name": "tp_anch_wood", "rgba": [0.42, 0.29, 0.18, 1.0], "roughness": 0.86, "tint": [0.42, 0.29, 0.18]},
        ],
        donor_map={
            "tp_anch_iron": "iron_forged",
            "tp_anch_wood": "wood_dark",
        },
        size_units=140,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
