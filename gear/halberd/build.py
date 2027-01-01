#!/usr/bin/env python3
"""Build Twilight Princess castle guard halberd (long timber polearm with spear tip, axe blade & rear beak hook)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Long castle guard halberd lying flat along Y (2.05m total length)
add_tube(bm, uv_layer, [(0.0, -1.00, 0.03), (0.0, 0.65, 0.03)], 0.022, segs=8, samples=4, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, 0.62, 0.03), (0.0, 1.04, 0.03)], [(0.008, 0.026), (0.002, 0.003)], segs=6, samples=3, mat_idx=1)  # spear tip
add_tube(bm, uv_layer, [(0.0, 0.56, 0.03), (0.14, 0.58, 0.03), (0.22, 0.56, 0.03)], [(0.012, 0.055), (0.008, 0.115), (0.003, 0.135)], segs=6, samples=4, mat_idx=1)  # axe blade
add_tube(bm, uv_layer, [(0.0, 0.58, 0.03), (-0.14, 0.56, 0.03), (-0.18, 0.50, 0.03)], [0.018, 0.012, 0.003], segs=5, samples=4, mat_idx=1)  # rear beak

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="halberd",
        materials=[
            {"name": "tp_halb_wood",  "rgba": [0.44, 0.28, 0.16, 1.0], "roughness": 0.80, "tint": [0.44, 0.28, 0.16]},
            {"name": "tp_halb_steel", "rgba": [0.68, 0.70, 0.74, 1.0], "roughness": 0.26, "metallic": 0.92, "tint": [0.68, 0.70, 0.74]},
        ],
        donor_map={"tp_halb_wood": "wood_dark", "tp_halb_steel": "iron_forged"},
        size_units=210,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
