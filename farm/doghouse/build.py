#!/usr/bin/env python3
"""Build Twilight Princess wooden doghouse (hollow interior, arched doorway, pitched roof & bone nameplate)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh
from mathutils import Matrix

add_box(bm, uv_layer, (0.08, 0.94, 0.04), (-0.34, 0.0, 0.02), mat_idx=1)
add_box(bm, uv_layer, (0.08, 0.94, 0.04), (0.34, 0.0, 0.02), mat_idx=1)
add_box(bm, uv_layer, (0.84, 0.98, 0.045), (0.0, 0.0, 0.062), mat_idx=1)

add_box(bm, uv_layer, (0.80, 0.045, 0.54), (0.0, 0.45, 0.35), mat_idx=0)
add_box(bm, uv_layer, (0.045, 0.92, 0.54), (-0.38, 0.0, 0.35), mat_idx=0)
add_box(bm, uv_layer, (0.045, 0.92, 0.54), (0.38, 0.0, 0.35), mat_idx=0)

add_box(bm, uv_layer, (0.70, 0.84, 0.015), (0.0, 0.0, 0.09), mat_idx=3)
add_box(bm, uv_layer, (0.70, 0.015, 0.50), (0.0, 0.42, 0.35), mat_idx=3)

add_box(bm, uv_layer, (0.21, 0.045, 0.54), (-0.295, -0.45, 0.35), mat_idx=0)
add_box(bm, uv_layer, (0.21, 0.045, 0.54), (0.295, -0.45, 0.35), mat_idx=0)
add_box(bm, uv_layer, (0.42, 0.045, 0.12), (0.0, -0.45, 0.56), mat_idx=0)

for sx in (-0.395, 0.395):
    for sy in (-0.46, 0.46):
        add_box(bm, uv_layer, (0.055, 0.055, 0.56), (sx, sy, 0.35), mat_idx=1)

add_box(bm, uv_layer, (0.04, 0.06, 0.44), (-0.195, -0.455, 0.305), mat_idx=1)
add_box(bm, uv_layer, (0.04, 0.06, 0.44), (0.195, -0.455, 0.305), mat_idx=1)
add_box(bm, uv_layer, (0.43, 0.06, 0.045), (0.0, -0.455, 0.52), mat_idx=1)

for sy in (-0.45, 0.45):
    v0 = bm.verts.new((-0.40, sy, 0.62))
    v1 = bm.verts.new((0.40, sy, 0.62))
    v2 = bm.verts.new((0.0, sy, 0.96))
    bm.faces.new((v0, v1, v2) if sy < 0 else (v1, v0, v2)).material_index = 0

roof_ang = math.atan2(0.34, 0.40)
for side in (-1, 1):
    m_rot = Matrix.Rotation(side * roof_ang, 4, 'Y')
    res = bmesh.ops.create_cube(bm, size=1.0)
    for v in res['verts']:
        v.co.x *= 0.62
        v.co.y *= 1.14
        v.co.z *= 0.045
        v.co = m_rot @ v.co
        v.co.x += side * 0.23
        v.co.z += 0.785
    for f in set(f for v in res['verts'] for f in v.link_faces):
        f.material_index = 2

add_box(bm, uv_layer, (0.075, 1.16, 0.06), (0.0, 0.0, 0.975), mat_idx=1)

add_box(bm, uv_layer, (0.18, 0.025, 0.048), (0.0, -0.472, 0.69), mat_idx=4)
for sx in (-0.09, 0.09):
    for sz in (-0.022, 0.022):
        add_sphere(bm, uv_layer, (sx, -0.472, 0.69 + sz), 0.026, segs=8, rings=4, scale=(1.0, 0.55, 1.0), mat_idx=4)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="doghouse",
        materials=[
            {"name": "tp_dog_wall", "rgba": [0.68, 0.50, 0.32, 1.0], "roughness": 0.82, "tint": [0.68, 0.50, 0.32]},
            {"name": "tp_dog_trim", "rgba": [0.42, 0.28, 0.18, 1.0], "roughness": 0.85, "tint": [0.42, 0.28, 0.18]},
            {"name": "tp_dog_roof", "rgba": [0.54, 0.24, 0.18, 1.0], "roughness": 0.82, "tint": [0.54, 0.24, 0.18]},
            {"name": "tp_dog_int", "rgba": [0.14, 0.10, 0.07, 1.0], "roughness": 0.95, "tint": [0.14, 0.10, 0.07]},
            {"name": "tp_dog_bone", "rgba": [0.90, 0.86, 0.76, 1.0], "roughness": 0.55, "tint": [0.90, 0.86, 0.76]},
        ],
        donor_map={
            "tp_dog_wall": "wood_plank",
            "tp_dog_trim": "wood_dark",
            "tp_dog_roof": "wood_dark",
            "tp_dog_int": "wood_dark",
            "tp_dog_bone": "ceramic_cream",
        },
        size_units=115,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
