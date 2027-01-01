#!/usr/bin/env python3
"""Build Twilight Princess collapsible brass hand spyglass (3 stepped brass/leather tubes & translucent glass lenses)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Collapsible 3-draw brass & leather spyglass lying along Y (0.38m long)
add_tube(bm, uv_layer, [(0.0, -0.18, 0.032), (0.0, -0.06, 0.032)], 0.018, segs=12, samples=2, mat_idx=0)  # eyepiece tube
add_tube(bm, uv_layer, [(0.0, -0.06, 0.032), (0.0,  0.06, 0.032)], 0.024, segs=12, samples=2, mat_idx=0)  # mid tube
add_tube(bm, uv_layer, [(0.0,  0.06, 0.032), (0.0,  0.20, 0.032)], 0.030, segs=14, samples=2, mat_idx=1)  # leather barrel
add_tube(bm, uv_layer, [(0.0,  0.18, 0.032), (0.0,  0.21, 0.032)], 0.033, segs=14, samples=2, mat_idx=0)  # brass objective rim
# Translucent glass lenses at both ends
add_sphere(bm, uv_layer, (0.0,  0.208, 0.032), 0.027, segs=10, rings=4, scale=(1.0, 0.25, 1.0), mat_idx=2)
add_sphere(bm, uv_layer, (0.0, -0.180, 0.032), 0.015, segs=8, rings=4, scale=(1.0, 0.25, 1.0), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="spyglass_hand",
        materials=[
            {"name": "tp_spy_brass",   "rgba": [0.86, 0.68, 0.26, 1.0], "roughness": 0.26, "metallic": 0.90, "tint": [0.86, 0.68, 0.26]},
            {"name": "tp_spy_leather", "rgba": [0.40, 0.24, 0.14, 1.0], "roughness": 0.68, "tint": [0.40, 0.24, 0.14]},
            {"name": "tp_spy_glass",   "rgba": [0.68, 0.86, 0.96, 1.0], "roughness": 0.08, "alpha": 0.40, "ior": 1.5, "tint": [0.68, 0.86, 0.96]},
        ],
        donor_map={"tp_spy_brass": "gold_ornate", "tp_spy_leather": "wood_dark", "tp_spy_glass": "glass_smooth"},
        size_units=42,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
