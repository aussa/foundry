#!/usr/bin/env python3
"""Build Twilight Princess chicken coop (elevated timber coop on legs, pitched roof, nesting box & slatted ramp)."""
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

for sx in (-0.48, 0.48):
    for sy in (-0.36, 0.36):
        add_box(bm, uv_layer, (0.08, 0.08, 0.36), (sx, sy, 0.18), mat_idx=1)

add_box(bm, uv_layer, (0.96, 0.04, 0.06), (0.0, 0.36, 0.14), mat_idx=1)
add_box(bm, uv_layer, (0.04, 0.72, 0.06), (-0.48, 0.0, 0.14), mat_idx=1)
add_box(bm, uv_layer, (0.04, 0.72, 0.06), (0.48, 0.0, 0.14), mat_idx=1)

add_box(bm, uv_layer, (1.10, 0.84, 0.05), (0.0, 0.0, 0.365), mat_idx=1)
add_box(bm, uv_layer, (1.10, 0.045, 0.66), (0.0, 0.40, 0.71), mat_idx=0)
add_box(bm, uv_layer, (0.045, 0.80, 0.66), (-0.53, 0.0, 0.71), mat_idx=0)
add_box(bm, uv_layer, (0.045, 0.80, 0.66), (0.53, 0.0, 0.71), mat_idx=0)

add_box(bm, uv_layer, (0.37, 0.045, 0.66), (-0.365, -0.40, 0.71), mat_idx=0)
add_box(bm, uv_layer, (0.37, 0.045, 0.66), (0.365, -0.40, 0.71), mat_idx=0)
add_box(bm, uv_layer, (0.38, 0.045, 0.22), (0.0, -0.40, 0.93), mat_idx=0)
add_box(bm, uv_layer, (0.04, 0.06, 0.45), (-0.18, -0.405, 0.61), mat_idx=1)
add_box(bm, uv_layer, (0.04, 0.06, 0.45), (0.18, -0.405, 0.61), mat_idx=1)
add_box(bm, uv_layer, (0.40, 0.06, 0.045), (0.0, -0.405, 0.835), mat_idx=1)

add_box(bm, uv_layer, (0.96, 0.02, 0.60), (0.0, 0.35, 0.70), mat_idx=3)
add_box(bm, uv_layer, (0.96, 0.70, 0.03), (0.0, 0.0, 0.405), mat_idx=4)

for sy in (-0.40, 0.40):
    v0 = bm.verts.new((-0.55, sy, 1.04))
    v1 = bm.verts.new((0.55, sy, 1.04))
    v2 = bm.verts.new((0.0, sy, 1.38))
    bm.faces.new((v0, v1, v2) if sy < 0 else (v1, v0, v2)).material_index = 0

roof_ang = math.atan2(0.34, 0.55)
for side in (-1, 1):
    m_rot = Matrix.Rotation(side * roof_ang, 4, 'Y')
    res = bmesh.ops.create_cube(bm, size=1.0)
    for v in res['verts']:
        v.co.x *= 0.74
        v.co.y *= 1.04
        v.co.z *= 0.045
        v.co = m_rot @ v.co
        v.co.x += side * 0.31
        v.co.z += 1.20
    for f in set(f for v in res['verts'] for f in v.link_faces):
        f.material_index = 2

add_box(bm, uv_layer, (0.07, 1.06, 0.06), (0.0, 0.0, 1.40), mat_idx=1)

add_box(bm, uv_layer, (0.28, 0.56, 0.34), (0.68, 0.0, 0.56), mat_idx=0)
m_lid = Matrix.Rotation(math.radians(16.0), 4, 'Y')
res = bmesh.ops.create_cube(bm, size=1.0)
for v in res['verts']:
    v.co.x *= 0.34
    v.co.y *= 0.62
    v.co.z *= 0.035
    v.co = m_lid @ v.co
    v.co.x += 0.69
    v.co.z += 0.74
for f in set(f for v in res['verts'] for f in v.link_faces):
    f.material_index = 2

ramp_ang = math.atan2(0.36, 0.58)
m_ramp = Matrix.Rotation(ramp_ang, 4, 'X')
res = bmesh.ops.create_cube(bm, size=1.0)
for v in res['verts']:
    v.co.x *= 0.30
    v.co.y *= 0.68
    v.co.z *= 0.03
    v.co = m_ramp @ v.co
    v.co.y -= 0.70
    v.co.z += 0.19
for f in set(f for v in res['verts'] for f in v.link_faces):
    f.material_index = 0

for k in range(5):
    t = (k + 0.5) / 5.0
    add_box(bm, uv_layer, (0.28, 0.025, 0.018), (0.0, -0.43 - 0.54 * t, 0.36 - 0.33 * t + 0.018), mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
min_z = min(v.co.z for v in bm.verts)
if min_z < 0:
    for v in bm.verts:
        v.co.z -= min_z
'''

def build():
    build_asset(
        out_dir=HERE,
        name="chicken_coop",
        materials=[
            {"name": "tp_coop_wall", "rgba": [0.64, 0.46, 0.28, 1.0], "roughness": 0.82, "tint": [0.64, 0.46, 0.28]},
            {"name": "tp_coop_dark", "rgba": [0.42, 0.29, 0.18, 1.0], "roughness": 0.86, "tint": [0.42, 0.29, 0.18]},
            {"name": "tp_coop_roof", "rgba": [0.46, 0.28, 0.20, 1.0], "roughness": 0.84, "tint": [0.46, 0.28, 0.20]},
            {"name": "tp_coop_int", "rgba": [0.14, 0.10, 0.07, 1.0], "roughness": 0.95, "tint": [0.14, 0.10, 0.07]},
            {"name": "tp_coop_straw", "rgba": [0.84, 0.70, 0.34, 1.0], "roughness": 0.88, "tint": [0.84, 0.70, 0.34]},
        ],
        donor_map={
            "tp_coop_wall": "wood_plank",
            "tp_coop_dark": "wood_dark",
            "tp_coop_roof": "wood_dark",
            "tp_coop_int": "wood_dark",
            "tp_coop_straw": "wood_plank",
        },
        size_units=160,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
