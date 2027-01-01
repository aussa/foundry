#!/usr/bin/env python3
"""Build Twilight Princess wooden-stock iron crossbow (carved tiller stock, steel prod bow, bowstring & stirrup)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Crossbow lying flat along Y (0.76m long x 0.68m wide)
add_tube(bm, uv_layer, [(0.0, -0.38, 0.045), (0.0, 0.0, 0.055), (0.0, 0.32, 0.055)], [(0.032, 0.022), (0.028, 0.026), (0.024, 0.024)], segs=6, samples=6, mat_idx=0)
# Steel prod bow curving backward across ±X at front (+Y = 0.28)
add_tube(bm, uv_layer, [(-0.34, 0.16, 0.06), (-0.18, 0.28, 0.06), (0.0, 0.31, 0.06), (0.18, 0.28, 0.06), (0.34, 0.16, 0.06)], [0.008, 0.014, 0.018, 0.014, 0.008], segs=6, samples=12, mat_idx=1)
# Taut bowstring
add_tube(bm, uv_layer, [(-0.34, 0.16, 0.06), (0.0, -0.04, 0.065), (0.34, 0.16, 0.06)], 0.004, segs=4, samples=4, mat_idx=2)
# Front foot stirrup loop
add_tube(bm, uv_layer, [(0.0, 0.32, 0.055), (-0.06, 0.42, 0.055), (0.0, 0.46, 0.055), (0.06, 0.42, 0.055), (0.0, 0.32, 0.055)], 0.008, segs=6, samples=10, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="crossbow",
        materials=[
            {"name": "tp_xbow_wood",   "rgba": [0.46, 0.28, 0.16, 1.0], "roughness": 0.78, "tint": [0.46, 0.28, 0.16]},
            {"name": "tp_xbow_iron",   "rgba": [0.30, 0.32, 0.36, 1.0], "roughness": 0.40, "metallic": 0.88, "tint": [0.30, 0.32, 0.36]},
            {"name": "tp_xbow_string", "rgba": [0.78, 0.72, 0.56, 1.0], "roughness": 0.88, "tint": [0.78, 0.72, 0.56]},
        ],
        donor_map={"tp_xbow_wood": "wood_dark", "tp_xbow_iron": "iron_forged", "tp_xbow_string": "ceramic_cream"},
        size_units=85,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
