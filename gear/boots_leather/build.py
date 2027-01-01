#!/usr/bin/env python3
"""Build Twilight Princess pair of traveler's leather boots (hollow cuffs, soles, heels & brass ankle buckles)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

for sx, sy, yaw in [(-0.09, 0.0, 0.08), (0.09, 0.02, -0.10)]:
    # Sole & heel
    add_box(bm, uv_layer, (0.10, 0.25, 0.022), (sx, sy - 0.03, 0.011), rot_z=yaw, mat_idx=1, bevel=0.005)
    add_box(bm, uv_layer, (0.09, 0.07, 0.036), (sx, sy + 0.055, 0.025), rot_z=yaw, mat_idx=1, bevel=0.005)
    # Foot vamp & hollow boot shaft
    add_tube(bm, uv_layer, [(sx, sy + 0.03, 0.05), (sx, sy - 0.05, 0.048), (sx, sy - 0.13, 0.032)], [(0.044, 0.048), (0.042, 0.048), (0.022, 0.038)], segs=10, samples=4, mat_idx=0)
    add_hollow_lathe(bm, uv_layer, [(0.048, 0.04), (0.054, 0.18), (0.064, 0.30)], wall_thickness=0.008, floor_z=0.06, segs=12, center=(sx, sy + 0.03, 0.0), mat_idx=0)
    # Folded leather top cuff & brass ankle strap
    add_lathe(bm, uv_layer, [(0.068, 0.25), (0.070, 0.30)], segs=12, center=(sx, sy + 0.03, 0.0), mat_idx=1, cap_bot=False, cap_top=False)
    add_box(bm, uv_layer, (0.020, 0.022, 0.022), (sx + (0.056 if sx > 0 else -0.056), sy + 0.03, 0.09), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="boots_leather",
        materials=[
            {"name": "tp_boot_leather", "rgba": [0.46, 0.28, 0.15, 1.0], "roughness": 0.65, "tint": [0.46, 0.28, 0.15]},
            {"name": "tp_boot_sole",    "rgba": [0.26, 0.16, 0.09, 1.0], "roughness": 0.78, "tint": [0.26, 0.16, 0.09]},
            {"name": "tp_boot_brass",   "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.86, "tint": [0.84, 0.66, 0.26]},
        ],
        donor_map={"tp_boot_leather": "wood_dark", "tp_boot_sole": "wood_dark", "tp_boot_brass": "gold_ornate"},
        size_units=36,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
