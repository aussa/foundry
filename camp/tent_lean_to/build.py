#!/usr/bin/env python3
"""Build Twilight Princess open-front lean-to camp shelter (4 timber posts, sloped canvas tarp & lashed cross-poles)."""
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

# Open-front timber & canvas lean-to shelter: 2.0m wide (X), 1.4m deep (Y), front height 1.55m, back height 0.90m
# 1. Four rustic timber corner posts
for sx in (-0.92, 0.92):
    add_tube(bm, uv_layer, [(sx, -0.64, 0.0), (sx, -0.64, 1.58)], [0.042, 0.036], segs=8, samples=3, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.64, 0.0), (sx,  0.64, 0.94)], [0.042, 0.036], segs=8, samples=3, mat_idx=0)

# Horizontal front & rear roof purlins + side rafters
add_tube(bm, uv_layer, [(-1.04, -0.64, 1.52), (1.04, -0.64, 1.52)], 0.034, segs=8, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-1.04,  0.64, 0.88), (1.04,  0.64, 0.88)], 0.034, segs=8, samples=2, mat_idx=0)
for sx in (-0.92, 0.0, 0.92):
    add_tube(bm, uv_layer, [(sx, -0.72, 1.56), (sx, 0.72, 0.84)], 0.028, segs=7, samples=2, mat_idx=0)

# 2. Sloped canvas tarp draped over the rafters with subtle sag
roof_ang = math.atan2(0.64, 1.28)
m_rot = Matrix.Rotation(-roof_ang, 4, 'X')
res = bmesh.ops.create_cube(bm, size=1.0)
for v in res['verts']:
    v.co.x *= 2.08
    v.co.y *= 1.56
    v.co.z *= 0.028
    v.co = m_rot @ v.co
    v.co.z += 1.24
for f in set(f for v in res['verts'] for f in v.link_faces):
    f.material_index = 1

# Back windbreak canvas wall hanging from rear purlin to ground
add_box(bm, uv_layer, (1.92, 0.024, 0.88), (0.0, 0.65, 0.44), mat_idx=1)

# Rope lashings at the 4 top post joints
for sx in (-0.92, 0.92):
    add_sphere(bm, uv_layer, (sx, -0.64, 1.52), 0.048, segs=8, rings=4, mat_idx=2)
    add_sphere(bm, uv_layer, (sx,  0.64, 0.88), 0.048, segs=8, rings=4, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="tent_lean_to",
        materials=[
            {"name": "tp_lean_wood",   "rgba": [0.42, 0.29, 0.18, 1.0], "roughness": 0.86, "tint": [0.42, 0.29, 0.18]},
            {"name": "tp_lean_canvas", "rgba": [0.76, 0.68, 0.52, 1.0], "roughness": 0.88, "tint": [0.76, 0.68, 0.52]},
            {"name": "tp_lean_rope",   "rgba": [0.64, 0.52, 0.32, 1.0], "roughness": 0.88, "tint": [0.64, 0.52, 0.32]},
        ],
        donor_map={
            "tp_lean_wood":   "wood_dark",
            "tp_lean_canvas": "ceramic_cream",
            "tp_lean_rope":   "wood_plank",
        },
        size_units=215,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
