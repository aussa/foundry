#!/usr/bin/env python3
"""Build Twilight Princess spoked wooden ship's helm (turned pedestal, brass-capped hub, rim & 8 turned spokes)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

add_box(bm, uv_layer, (0.38, 0.34, 0.07), (0.0, 0.08, 0.035), mat_idx=0, bevel=0.008)
add_box(bm, uv_layer, (0.24, 0.22, 0.82), (0.0, 0.08, 0.48), mat_idx=0, bevel=0.010)
add_box(bm, uv_layer, (0.28, 0.26, 0.06), (0.0, 0.08, 0.90), mat_idx=1, bevel=0.006)

add_tube(bm, uv_layer, [(0.0, 0.08, 0.78), (0.0, -0.14, 0.78)], 0.032, segs=10, samples=2, mat_idx=2)

wz, wy = 0.78, -0.12
add_tube(bm, uv_layer, [(0.0, wy + 0.05, wz), (0.0, wy - 0.05, wz)], [0.082, 0.076], segs=12, samples=2, mat_idx=0)
add_sphere(bm, uv_layer, (0.0, wy - 0.058, wz), 0.056, segs=10, rings=5, scale=(1.0, 0.45, 1.0), mat_idx=2)

rim_pts = [(0.33 * math.cos(2 * math.pi * j / 24), wy, wz + 0.33 * math.sin(2 * math.pi * j / 24)) for j in range(25)]
add_tube(bm, uv_layer, rim_pts, 0.030, segs=8, samples=24, mat_idx=1)
brass_pts = [(0.295 * math.cos(2 * math.pi * j / 24), wy, wz + 0.295 * math.sin(2 * math.pi * j / 24)) for j in range(25)]
add_tube(bm, uv_layer, brass_pts, 0.010, segs=6, samples=24, mat_idx=2)

for i in range(8):
    a = (i / 8.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    pts = [(r * ca, wy, wz + r * sa) for r in (0.06, 0.22, 0.35, 0.42, 0.47)]
    add_tube(bm, uv_layer, pts, [0.018, 0.016, 0.018, 0.024, 0.016], segs=8, samples=6, mat_idx=0)
    if i == 2:
        add_sphere(bm, uv_layer, (0.475 * ca, wy, wz + 0.475 * sa), 0.022, segs=8, rings=4, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="ship_helm",
        materials=[
            {"name": "tp_helm_wood",  "rgba": [0.46, 0.28, 0.16, 1.0], "roughness": 0.70, "tint": [0.46, 0.28, 0.16]},
            {"name": "tp_helm_rim",   "rgba": [0.58, 0.38, 0.22, 1.0], "roughness": 0.65, "tint": [0.58, 0.38, 0.22]},
            {"name": "tp_helm_brass", "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.88, "tint": [0.84, 0.66, 0.26]},
        ],
        donor_map={
            "tp_helm_wood":  "wood_dark",
            "tp_helm_rim":   "wood_plank",
            "tp_helm_brass": "gold_ornate",
        },
        size_units=130,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
