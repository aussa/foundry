#!/usr/bin/env python3
"""Build Twilight Princess double-bladed iron battleaxe (wood haft, iron bands, twin crescent blades & top spike)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Double-bladed battleaxe lying flat along Y (1.15m long)
add_tube(bm, uv_layer, [(0.0, -0.58, 0.03), (0.0, 0.48, 0.03)], [0.024, 0.022], segs=8, samples=4, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, 0.24, 0.03), (0.0, 0.42, 0.03)], 0.034, segs=8, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, 0.42, 0.03), (0.0, 0.56, 0.03)], [0.020, 0.003], segs=6, samples=2, mat_idx=2)
# Twin flared crescent axe blades on ±X
for side in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(0.0, 0.33, 0.03), (side * 0.14, 0.33, 0.03), (side * 0.24, 0.33, 0.03)], [(0.016, 0.055), (0.010, 0.115), (0.003, 0.145)], segs=6, samples=4, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="battleaxe",
        materials=[
            {"name": "tp_baxe_wood",  "rgba": [0.46, 0.30, 0.18, 1.0], "roughness": 0.80, "tint": [0.46, 0.30, 0.18]},
            {"name": "tp_baxe_iron",  "rgba": [0.28, 0.30, 0.34, 1.0], "roughness": 0.46, "metallic": 0.86, "tint": [0.28, 0.30, 0.34]},
            {"name": "tp_baxe_steel", "rgba": [0.68, 0.70, 0.74, 1.0], "roughness": 0.26, "metallic": 0.92, "tint": [0.68, 0.70, 0.74]},
        ],
        donor_map={"tp_baxe_wood": "wood_dark", "tp_baxe_iron": "iron_forged", "tp_baxe_steel": "iron_forged"},
        size_units=120,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
