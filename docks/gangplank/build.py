#!/usr/bin/env python3
"""Build Twilight Princess slatted wooden gangplank (side stringers, traction cleats & iron end hooks)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Slatted wooden boarding ramp: 0.92m wide (X) x 2.30m long (Y), flat at z = 0
# 1. Twin heavy longitudinal side stringers + center support rail
for sx in (-0.42, 0.0, 0.42):
    add_box(bm, uv_layer, (0.075, 2.30, 0.085), (sx, 0.0, 0.0425), mat_idx=1, bevel=0.006)

# 2. Four long deck planks laid along Y
for sx in (-0.31, -0.105, 0.105, 0.31):
    add_box(bm, uv_layer, (0.195, 2.28, 0.036), (sx, 0.0, 0.102), mat_idx=0, bevel=0.004, uv_scale=2.0)

# 3. Eight raised horizontal anti-slip traction cleats spaced along the ramp
for i in range(8):
    py = -0.96 + i * 0.275
    add_box(bm, uv_layer, (0.86, 0.048, 0.026), (0.0, py, 0.132), mat_idx=1, bevel=0.004)

# 4. Iron edge-guard brackets & twin mooring hooks at the ship-end (+Y)
add_box(bm, uv_layer, (0.92, 0.06, 0.045), (0.0, 1.13, 0.105), mat_idx=2, bevel=0.004)
add_box(bm, uv_layer, (0.92, 0.06, 0.045), (0.0, -1.13, 0.105), mat_idx=2, bevel=0.004)
for sx in (-0.32, 0.32):
    add_tube(bm, uv_layer, [(sx, 1.14, 0.10), (sx, 1.24, 0.10), (sx, 1.26, 0.04)], 0.014, segs=6, samples=6, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="gangplank",
        materials=[
            {"name": "tp_gang_plank", "rgba": [0.60, 0.46, 0.30, 1.0], "roughness": 0.84, "tint": [0.60, 0.46, 0.30]},
            {"name": "tp_gang_rail",  "rgba": [0.40, 0.28, 0.18, 1.0], "roughness": 0.88, "tint": [0.40, 0.28, 0.18]},
            {"name": "tp_gang_iron",  "rgba": [0.28, 0.29, 0.32, 1.0], "roughness": 0.45, "metallic": 0.84, "tint": [0.28, 0.29, 0.32]},
        ],
        donor_map={
            "tp_gang_plank": "wood_plank",
            "tp_gang_rail":  "wood_dark",
            "tp_gang_iron":  "iron_forged",
        },
        size_units=235,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
