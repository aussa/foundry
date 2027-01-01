#!/usr/bin/env python3
"""Build Twilight Princess heavy iron warhammer (banded timber haft, massive beveled iron head & brass trim)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

add_tube(bm, uv_layer, [(0.0, -0.58, 0.08), (0.0, 0.48, 0.08)], [0.024, 0.026], segs=8, samples=4, mat_idx=0)
add_box(bm, uv_layer, (0.32, 0.17, 0.16), (0.0, 0.34, 0.08), mat_idx=1, bevel=0.022)
for sx in (-0.155, 0.155):
    add_box(bm, uv_layer, (0.025, 0.15, 0.14), (sx, 0.34, 0.08), mat_idx=2, bevel=0.006)
add_tube(bm, uv_layer, [(0.0, 0.42, 0.08), (0.0, 0.54, 0.08)], [0.024, 0.004], segs=6, samples=2, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="warhammer",
        materials=[
            {"name": "tp_wham_wood",  "rgba": [0.44, 0.28, 0.16, 1.0], "roughness": 0.80, "tint": [0.44, 0.28, 0.16]},
            {"name": "tp_wham_iron",  "rgba": [0.28, 0.30, 0.34, 1.0], "roughness": 0.42, "metallic": 0.88, "tint": [0.28, 0.30, 0.34]},
            {"name": "tp_wham_brass", "rgba": [0.80, 0.62, 0.24, 1.0], "roughness": 0.34, "metallic": 0.86, "tint": [0.80, 0.62, 0.24]},
        ],
        donor_map={"tp_wham_wood": "wood_dark", "tp_wham_iron": "iron_forged", "tp_wham_brass": "gold_ornate"},
        size_units=115,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
