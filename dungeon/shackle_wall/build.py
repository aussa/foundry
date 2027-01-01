#!/usr/bin/env python3
"""Build Twilight Princess wall-mounted iron wrist shackles (bolted iron wall plates, hanging chains & hinged cuffs)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Wall-mounted dungeon iron wrist shackles (twin wall plates, continuous hanging chains & heavy iron cuffs)
for sx in (-0.28, 0.28):
    # Bolted iron wall mounting plate at y = 0, z = 0.72
    add_box(bm, uv_layer, (0.14, 0.032, 0.14), (sx, 0.0, 0.72), mat_idx=0, bevel=0.006)
    for dx in (-0.045, 0.045):
        for dz in (-0.045, 0.045):
            add_sphere(bm, uv_layer, (sx + dx, -0.020, 0.72 + dz), 0.011, segs=6, rings=3, mat_idx=1)
    # Heavy forged iron U-staple / eye-bolt bolted directly into the wall plate (y = 0.0 to -0.052)
    add_tube(bm, uv_layer, [(sx, 0.0, 0.745), (sx, -0.048, 0.745), (sx, -0.052, 0.72), (sx, -0.048, 0.695), (sx, 0.0, 0.695)], 0.012, segs=6, samples=10, mat_idx=1)
    # Iron anchor ring looped directly through the eye-bolt at y = -0.042
    pts = [(sx + 0.036 * math.cos(2 * math.pi * j / 12), -0.042, 0.695 + 0.036 * math.sin(2 * math.pi * j / 12)) for j in range(13)]
    add_tube(bm, uv_layer, pts, 0.010, segs=6, samples=12, mat_idx=0)

    # Continuous hanging chain descending from the bottom of the anchor ring all the way into the wrist cuff swivel
    add_tube(bm, uv_layer, [(sx, -0.042, 0.66), (sx, -0.042, 0.175)], 0.008, segs=5, samples=2, mat_idx=0)
    for k in range(11):
        cz = 0.63 - k * 0.044
        add_sphere(bm, uv_layer, (sx, -0.042, cz), 0.015, segs=6, rings=4, scale=(0.65, 1.0, 1.55) if k % 2 == 0 else (1.0, 0.65, 1.55), mat_idx=0)

    # Heavy hinged iron wrist cuff suspended vertically in the XZ plane directly from the bottom chain link
    add_sphere(bm, uv_layer, (sx, -0.042, 0.195), 0.018, segs=6, rings=4, mat_idx=1)
    cuff_pts = [(sx + 0.068 * math.cos(2 * math.pi * j / 14), -0.042, 0.125 + 0.068 * math.sin(2 * math.pi * j / 14)) for j in range(15)]
    add_tube(bm, uv_layer, cuff_pts, (0.018, 0.012), segs=6, samples=14, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="shackle_wall",
        materials=[
            {"name": "tp_shkl_iron", "rgba": [0.22, 0.23, 0.26, 1.0], "roughness": 0.48, "metallic": 0.85, "tint": [0.22, 0.23, 0.26]},
            {"name": "tp_shkl_bolt", "rgba": [0.38, 0.40, 0.44, 1.0], "roughness": 0.36, "metallic": 0.90, "tint": [0.38, 0.40, 0.44]},
        ],
        donor_map={
            "tp_shkl_iron": "iron_forged",
            "tp_shkl_bolt": "iron_forged",
        },
        size_units=85,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
