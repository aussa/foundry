#!/usr/bin/env python3
"""Build Twilight Princess wooden stringed lute (pear-shaped soundbox, rosette soundhole, angled pegbox & 6 strings)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Wooden stringed lute lying flat along Y (0.74m long)
add_sphere(bm, uv_layer, (0.0, -0.14, 0.065), 0.14, segs=16, rings=10, scale=(1.0, 1.32, 0.48), mat_idx=0)  # pear body
add_sphere(bm, uv_layer, (0.0, -0.14, 0.125), 0.042, segs=12, rings=4, scale=(1.0, 1.0, 0.18), mat_idx=2)  # dark soundhole
add_box(bm, uv_layer, (0.09, 0.022, 0.014), (0.0, -0.24, 0.122), mat_idx=1)  # bridge
# Neck & angled pegbox
add_box(bm, uv_layer, (0.048, 0.30, 0.022), (0.0, 0.16, 0.112), mat_idx=1)
add_tube(bm, uv_layer, [(0.0, 0.31, 0.112), (0.0, 0.40, 0.085)], (0.014, 0.026), segs=6, samples=2, mat_idx=1)
# 5 strings spanning from bridge to nut
for i in range(5):
    sx = -0.018 + i * 0.009
    add_tube(bm, uv_layer, [(sx, -0.24, 0.130), (sx, 0.30, 0.125)], 0.0022, segs=4, samples=2, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="lute",
        materials=[
            {"name": "tp_lute_body", "rgba": [0.64, 0.42, 0.22, 1.0], "roughness": 0.58, "tint": [0.64, 0.42, 0.22]},
            {"name": "tp_lute_neck", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.65, "tint": [0.36, 0.22, 0.12]},
            {"name": "tp_lute_hole", "rgba": [0.12, 0.09, 0.07, 1.0], "roughness": 0.90, "tint": [0.12, 0.09, 0.07]},
            {"name": "tp_lute_str",  "rgba": [0.88, 0.78, 0.46, 1.0], "roughness": 0.35, "metallic": 0.70, "tint": [0.88, 0.78, 0.46]},
        ],
        donor_map={"tp_lute_body": "wood_plank", "tp_lute_neck": "wood_dark", "tp_lute_hole": "wood_dark", "tp_lute_str": "gold_ornate"},
        size_units=78,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
