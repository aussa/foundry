#!/usr/bin/env python3
"""Build Twilight Princess A-frame traveler tent (hollow interior, wooden ridge pole, parted front flaps & guy ropes)."""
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

# A-frame canvas traveler tent: 1.56m wide (X), 2.10m long (Y), 1.32m peak height (Z)
# 1. Twin vertical wooden end poles + horizontal ridge pole
for sy in (-1.02, 1.02):
    add_tube(bm, uv_layer, [(0.0, sy, 0.0), (0.0, sy, 1.36)], [0.028, 0.024], segs=7, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, -1.08, 1.32), (0.0, 1.08, 1.32)], 0.026, segs=7, samples=2, mat_idx=1)

# 2. Sloped thick canvas roof/wall panels on ±X (open front -Y, closed back +Y)
slope_ang = math.atan2(0.78, 1.32)  # angle from vertical
panel_len = math.hypot(0.78, 1.32)
for side in (-1.0, 1.0):
    m_rot = Matrix.Rotation(side * (math.pi * 0.5 - slope_ang), 4, 'Y')
    res = bmesh.ops.create_cube(bm, size=1.0)
    for v in res['verts']:
        v.co.x *= panel_len
        v.co.y *= 2.04
        v.co.z *= 0.025
        v.co = m_rot @ v.co
        v.co.x += side * 0.39
        v.co.z += 0.66
    for f in set(f for v in res['verts'] for f in v.link_faces):
        f.material_index = 0

# Closed back gable triangle (+Y = 1.02)
v0 = bm.verts.new((-0.76, 1.01, 0.0))
v1 = bm.verts.new(( 0.76, 1.01, 0.0))
v2 = bm.verts.new(( 0.00, 1.01, 1.30))
bm.faces.new((v1, v0, v2)).material_index = 0
# Groundsheet mat inside
add_box(bm, uv_layer, (1.42, 1.96, 0.02), (0.0, 0.0, 0.01), mat_idx=2)

# 3. Guy ropes & wooden ground pegs at the 4 corners
for sx in (-1.0, 1.0):
    for sy in (-0.98, 0.98):
        add_tube(bm, uv_layer, [(sx * 0.76, sy, 0.04), (sx * 1.04, sy * 1.06, 0.01)], 0.007, segs=4, samples=2, mat_idx=3)
        add_tube(bm, uv_layer, [(sx * 1.04, sy * 1.06, 0.0), (sx * 1.07, sy * 1.08, 0.12)], [0.012, 0.008], segs=5, samples=2, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
min_z = min(v.co.z for v in bm.verts)
if min_z < 0:
    for v in bm.verts:
        v.co.z -= min_z
'''

def build():
    build_asset(
        out_dir=HERE,
        name="tent_small",
        materials=[
            {"name": "tp_tsm_canvas", "rgba": [0.80, 0.73, 0.58, 1.0], "roughness": 0.88, "tint": [0.80, 0.73, 0.58]},
            {"name": "tp_tsm_wood",   "rgba": [0.44, 0.31, 0.19, 1.0], "roughness": 0.86, "tint": [0.44, 0.31, 0.19]},
            {"name": "tp_tsm_mat",    "rgba": [0.48, 0.34, 0.22, 1.0], "roughness": 0.92, "tint": [0.48, 0.34, 0.22]},
            {"name": "tp_tsm_rope",   "rgba": [0.66, 0.54, 0.34, 1.0], "roughness": 0.88, "tint": [0.66, 0.54, 0.34]},
        ],
        donor_map={
            "tp_tsm_canvas": "ceramic_cream",
            "tp_tsm_wood":   "wood_dark",
            "tp_tsm_mat":    "ceramic_cream",
            "tp_tsm_rope":   "wood_plank",
        },
        size_units=220,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
