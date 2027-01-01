#!/usr/bin/env python3
"""Build Twilight Princess folded fabric travel cloak (layered forest-green wool folds with gold clasp brooch)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Layered folded traveler's wool cloak (0.48w x 0.38d x 0.14h)
add_box(bm, uv_layer, (0.46, 0.36, 0.045), (0.0, 0.0, 0.022), mat_idx=0, bevel=0.015)
add_box(bm, uv_layer, (0.44, 0.34, 0.045), (0.008, -0.006, 0.064), rot_z=0.05, mat_idx=1, bevel=0.015)
add_box(bm, uv_layer, (0.40, 0.30, 0.040), (-0.006, 0.008, 0.104), rot_z=-0.04, mat_idx=0, bevel=0.014)
# Gold cloak clasp brooch resting on top
add_sphere(bm, uv_layer, (0.08, -0.05, 0.128), 0.032, segs=10, rings=5, scale=(1.2, 1.0, 0.38), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="cloak_folded",
        materials=[
            {"name": "tp_clk_green", "rgba": [0.22, 0.42, 0.22, 1.0], "roughness": 0.90, "tint": [0.22, 0.42, 0.22]},
            {"name": "tp_clk_dark",  "rgba": [0.16, 0.32, 0.16, 1.0], "roughness": 0.92, "tint": [0.16, 0.32, 0.16]},
            {"name": "tp_clk_gold",  "rgba": [0.86, 0.68, 0.26, 1.0], "roughness": 0.28, "metallic": 0.88, "tint": [0.86, 0.68, 0.26]},
        ],
        donor_map={"tp_clk_green": "ceramic_cream", "tp_clk_dark": "ceramic_cream", "tp_clk_gold": "gold_ornate"},
        size_units=50,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
