#!/usr/bin/env python3
"""Build Twilight Princess mineable crystal outcrop node (dark rock matrix with clustered hexagonal glowing crystal spires)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh
from mathutils import Vector, Matrix

# Dark host rock boulder base
add_sphere(bm, uv_layer, (0.0, 0.0, 0.18), 0.42, segs=10, rings=6, scale=(1.2, 1.0, 0.62), mat_idx=0)

# 7 hexagonal crystal prisms erupting from the rock at varied angles
crystals = [
    ( 0.00,  0.00, 0.24, 0.11, 0.68,  0.05,  0.08, 1),
    (-0.18, -0.10, 0.20, 0.085, 0.52, -0.35,  0.22, 1),
    ( 0.20, -0.08, 0.18, 0.090, 0.48,  0.32,  0.28, 2),
    ( 0.06,  0.18, 0.20, 0.080, 0.54,  0.18, -0.36, 1),
    (-0.16,  0.16, 0.18, 0.070, 0.42, -0.28, -0.30, 2),
    ( 0.26,  0.12, 0.14, 0.065, 0.36,  0.48, -0.20, 1),
    (-0.28, -0.04, 0.14, 0.060, 0.34, -0.52,  0.12, 2),
]
for cx, cy, cz, r, h, rx, ry, mat in crystals:
    n0 = len(bm.verts)
    add_lathe(bm, uv_layer, [(r, cz), (r * 0.92, cz + h * 0.78), (0.003, cz + h)], segs=6, center=(cx, cy, 0.0), mat_idx=mat)
    c = Vector((cx, cy, cz))
    m = Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X')
    bm.verts.ensure_lookup_table()
    for v in bm.verts[n0:]:
        v.co = c + (m @ (v.co - c))

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="crystal_node",
        materials=[
            {"name": "tp_crys_rock", "rgba": [0.32, 0.32, 0.34, 1.0], "roughness": 0.92, "tint": [0.32, 0.32, 0.34]},
            {"name": "tp_crys_cyan", "rgba": [0.22, 0.82, 0.94, 1.0], "roughness": 0.18, "alpha": 0.82, "tint": [0.22, 0.82, 0.94]},
            {"name": "tp_crys_blue", "rgba": [0.26, 0.56, 0.96, 1.0], "roughness": 0.20, "alpha": 0.84, "tint": [0.26, 0.56, 0.96]},
        ],
        donor_map={"tp_crys_rock": "stone_dark", "tp_crys_cyan": "glass_smooth", "tp_crys_blue": "glass_smooth"},
        size_units=105,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
