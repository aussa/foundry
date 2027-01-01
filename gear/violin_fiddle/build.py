#!/usr/bin/env python3
"""Build Twilight Princess wooden violin/fiddle & bow (figure-8 body, neck, scroll, strings & companion bow)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Wooden fiddle lying flat along Y (0.60m long) + horsehair bow resting beside it
add_sphere(bm, uv_layer, (0.0, -0.18, 0.032), 0.10, segs=14, rings=8, scale=(1.05, 1.0, 0.32), mat_idx=0)  # lower bout
add_sphere(bm, uv_layer, (0.0, -0.02, 0.032), 0.082, segs=14, rings=8, scale=(1.0, 0.95, 0.32), mat_idx=0)  # upper bout
add_box(bm, uv_layer, (0.028, 0.24, 0.020), (0.0, 0.16, 0.042), mat_idx=1)  # fingerboard & neck
add_sphere(bm, uv_layer, (0.0, 0.29, 0.044), 0.018, segs=8, rings=5, mat_idx=0)  # scroll
add_box(bm, uv_layer, (0.042, 0.010, 0.016), (0.0, -0.14, 0.064), mat_idx=0)  # bridge
for i in range(4):
    sx = -0.010 + i * 0.0067
    add_tube(bm, uv_layer, [(sx, -0.22, 0.066), (sx, 0.26, 0.056)], 0.0018, segs=4, samples=2, mat_idx=2)

# Companion wooden fiddle bow resting beside at x = 0.16
add_tube(bm, uv_layer, [(0.16, -0.28, 0.018), (0.16, 0.0, 0.024), (0.16, 0.28, 0.018)], 0.006, segs=5, samples=6, mat_idx=1)
add_tube(bm, uv_layer, [(0.16, -0.27, 0.008), (0.16, 0.27, 0.008)], 0.003, segs=4, samples=2, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="violin_fiddle",
        materials=[
            {"name": "tp_viol_body", "rgba": [0.62, 0.34, 0.16, 1.0], "roughness": 0.45, "tint": [0.62, 0.34, 0.16]},
            {"name": "tp_viol_neck", "rgba": [0.22, 0.15, 0.11, 1.0], "roughness": 0.55, "tint": [0.22, 0.15, 0.11]},
            {"name": "tp_viol_hair", "rgba": [0.88, 0.84, 0.72, 1.0], "roughness": 0.65, "tint": [0.88, 0.84, 0.72]},
        ],
        donor_map={"tp_viol_body": "wood_plank", "tp_viol_neck": "wood_dark", "tp_viol_hair": "ceramic_cream"},
        size_units=62,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
