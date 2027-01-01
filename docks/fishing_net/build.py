#!/usr/bin/env python3
"""Build Twilight Princess draped fishing net (wooden drying rail, continuous over-rail 3D net mesh, cork floats & weights)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# 1. Twin wooden posts + horizontal top rail (rail center at z = 0.98, radius = 0.032)
for sx in (-0.68, 0.68):
    add_tube(bm, uv_layer, [(sx, 0.0, 0.0), (sx, 0.0, 1.04)], [0.045, 0.038], segs=8, samples=3, mat_idx=0)
add_tube(bm, uv_layer, [(-0.76, 0.0, 0.98), (0.76, 0.0, 0.98)], 0.032, segs=8, samples=3, mat_idx=0)

# 2. Continuous draped 3D net cords looping cleanly OVER the top of the wooden rail (z = 1.016)
nx, nz = 10, 6
x_min, x_max = -0.58, 0.58

for ix in range(nx + 1):
    tx = ix / nx
    x = x_min + (x_max - x_min) * tx
    # Front hanging leg (from bottom up to rail), over the top of the rail, down the back leg!
    pts = []
    for iz in range(nz, 0, -1):
        tz = iz / nz
        z = 0.98 - tz * 0.86
        y = -(0.036 + 0.075 * math.sin(tz * math.pi * 0.7) + 0.025 * math.sin(tx * math.pi))
        pts.append((x, y, z))
    # Smooth arch directly over the top of the wooden rail
    pts.append((x, -0.036, 0.985))
    pts.append((x, -0.022, 1.012))
    pts.append((x,  0.000, 1.018))
    pts.append((x,  0.022, 1.012))
    pts.append((x,  0.036, 0.985))
    for iz in range(1, nz + 1):
        tz = iz / nz
        z = 0.98 - tz * 0.86
        y = (0.036 + 0.075 * math.sin(tz * math.pi * 0.7) + 0.025 * math.sin(tx * math.pi))
        pts.append((x, y, z))
    add_tube(bm, uv_layer, pts, 0.005, segs=4, samples=18, mat_idx=1)

# Horizontal catenary cords on both front & back sides
for side in (-1.0, 1.0):
    for iz in range(1, nz + 1):
        tz = iz / nz
        z_base = 0.98 - tz * 0.86
        pts = [
            (x_min + (x_max - x_min) * (ix / nx),
             side * (0.036 + 0.075 * math.sin(tz * math.pi * 0.7) + 0.025 * math.sin((ix / nx) * math.pi)),
             z_base - 0.055 * math.sin((ix / nx) * math.pi) * tz)
            for ix in range(nx + 1)
        ]
        add_tube(bm, uv_layer, pts, 0.005, segs=4, samples=10, mat_idx=1)

# 3. Cork floats along front bottom edge + lead sinkers along back bottom edge
for ix in range(0, nx + 1, 2):
    tx = ix / nx
    x = x_min + (x_max - x_min) * tx
    sag = 0.055 * math.sin(tx * math.pi)
    add_sphere(bm, uv_layer, (x, -0.100, 0.12 - sag), 0.024, segs=8, rings=5, scale=(1.25, 0.85, 0.85), mat_idx=2)
    add_sphere(bm, uv_layer, (x,  0.100, 0.12 - sag), 0.015, segs=6, rings=4, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
min_z = min(v.co.z for v in bm.verts)
if min_z < 0:
    for v in bm.verts:
        v.co.z -= min_z
'''

def build():
    build_asset(
        out_dir=HERE,
        name="fishing_net",
        materials=[
            {"name": "tp_net_wood", "rgba": [0.42, 0.30, 0.19, 1.0], "roughness": 0.86, "tint": [0.42, 0.30, 0.19]},
            {"name": "tp_net_cord", "rgba": [0.68, 0.58, 0.40, 1.0], "roughness": 0.90, "tint": [0.68, 0.58, 0.40]},
            {"name": "tp_net_cork", "rgba": [0.76, 0.54, 0.32, 1.0], "roughness": 0.85, "tint": [0.76, 0.54, 0.32]},
            {"name": "tp_net_lead", "rgba": [0.28, 0.30, 0.34, 1.0], "roughness": 0.50, "metallic": 0.80, "tint": [0.28, 0.30, 0.34]},
        ],
        donor_map={
            "tp_net_wood": "wood_dark",
            "tp_net_cord": "wood_plank",
            "tp_net_cork": "wood_plank",
            "tp_net_lead": "iron_forged",
        },
        size_units=150,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
