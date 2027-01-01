#!/usr/bin/env python3
"""Build Twilight Princess horse saddle (leather saddle with blanket, pommel, cantle, skirts & stirrups)."""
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

def add_arched_sheet(y_min, y_max, arch_w, arch_h, z_base, thick, mat_idx, ny=10, nx=12):
    top_grid = []
    bot_grid = []
    for iy in range(ny + 1):
        ty = iy / ny
        y = y_min + (y_max - y_min) * ty
        t_row = []
        b_row = []
        for ix in range(nx + 1):
            tx = (ix / nx) * 2.0 - 1.0
            x = tx * arch_w
            z = z_base + arch_h * (1.0 - tx * tx)
            dip = 0.03 * math.sin(ty * math.pi) * (1.0 - abs(tx))
            z -= dip
            t_row.append(bm.verts.new((x, y, z + thick * 0.5)))
            b_row.append(bm.verts.new((x, y, z - thick * 0.5)))
        top_grid.append(t_row)
        bot_grid.append(b_row)
    for iy in range(ny):
        for ix in range(nx):
            f1 = bm.faces.new((top_grid[iy][ix], top_grid[iy+1][ix], top_grid[iy+1][ix+1], top_grid[iy][ix+1]))
            f1.material_index = mat_idx
            f2 = bm.faces.new((bot_grid[iy][ix], bot_grid[iy][ix+1], bot_grid[iy+1][ix+1], bot_grid[iy+1][ix]))
            f2.material_index = mat_idx
    for ix in range(nx):
        for iy, rev in [(0, False), (ny, True)]:
            vs = (bot_grid[iy][ix], top_grid[iy][ix], top_grid[iy][ix+1], bot_grid[iy][ix+1])
            if rev:
                vs = tuple(reversed(vs))
            f = bm.faces.new(vs)
            f.material_index = mat_idx
    for iy in range(ny):
        for ix, rev in [(0, True), (nx, False)]:
            vs = (bot_grid[iy][ix], top_grid[iy][ix], top_grid[iy+1][ix], bot_grid[iy+1][ix])
            if rev:
                vs = tuple(reversed(vs))
            f = bm.faces.new(vs)
            f.material_index = mat_idx

# Crimson saddle blanket & gold trim
add_arched_sheet(-0.34, 0.34, 0.30, 0.24, 0.015, 0.018, 2, ny=10, nx=12)
add_arched_sheet(-0.345, -0.31, 0.302, 0.242, 0.015, 0.022, 3, ny=2, nx=12)
add_arched_sheet(0.31, 0.345, 0.302, 0.242, 0.015, 0.022, 3, ny=2, nx=12)

# Leather saddle skirts
add_arched_sheet(-0.28, 0.28, 0.27, 0.22, 0.05, 0.022, 0, ny=10, nx=12)

# Contoured saddle seat
seat_ny, seat_nx = 12, 8
seat_top, seat_bot = [], []
for iy in range(seat_ny + 1):
    ty = iy / seat_ny
    y = -0.24 + 0.48 * ty
    if ty < 0.25:
        rise = 0.095 * ((0.25 - ty) / 0.25) ** 1.6
        w = 0.145 * (0.75 + 0.25 * (ty / 0.25))
    elif ty > 0.78:
        rise = 0.085 * ((ty - 0.78) / 0.22) ** 1.6
        w = 0.135 * (0.65 + 0.35 * ((1.0 - ty) / 0.22))
    else:
        rise = 0.0
        w = 0.145 - 0.02 * math.sin((ty - 0.25) / 0.53 * math.pi)
    t_row, b_row = [], []
    for ix in range(seat_nx + 1):
        tx = (ix / seat_nx) * 2.0 - 1.0
        x = tx * w
        arch = 0.042 * (1.0 - tx * tx)
        z = 0.232 + arch + rise
        t_row.append(bm.verts.new((x, y, z + 0.024)))
        # Extend seat underside firmly down into the leather skirts so there is zero gap
        b_row.append(bm.verts.new((x, y, z - 0.048)))
    seat_top.append(t_row)
    seat_bot.append(b_row)

for iy in range(seat_ny):
    for ix in range(seat_nx):
        f1 = bm.faces.new((seat_top[iy][ix], seat_top[iy+1][ix], seat_top[iy+1][ix+1], seat_top[iy][ix+1]))
        f1.material_index = 1
        f2 = bm.faces.new((seat_bot[iy][ix], seat_bot[iy][ix+1], seat_bot[iy+1][ix+1], seat_bot[iy+1][ix]))
        f2.material_index = 0
for ix in range(seat_nx):
    for iy, rev in [(0, False), (seat_ny, True)]:
        vs = (seat_bot[iy][ix], seat_top[iy][ix], seat_top[iy][ix+1], seat_bot[iy][ix+1])
        if rev:
            vs = tuple(reversed(vs))
        f = bm.faces.new(vs)
        f.material_index = 0
for iy in range(seat_ny):
    for ix, rev in [(0, True), (seat_nx, False)]:
        vs = (seat_bot[iy][ix], seat_top[iy][ix], seat_top[iy+1][ix], seat_bot[iy+1][ix])
        if rev:
            vs = tuple(reversed(vs))
        f = bm.faces.new(vs)
        f.material_index = 0

# Pommel horn at front (+Y) anchored solidly into the seat front
horn_prof = [
    (0.040, 0.30), (0.028, 0.365), (0.022, 0.395),
    (0.040, 0.422), (0.042, 0.435), (0.015, 0.442),
]
add_lathe(bm, uv_layer, horn_prof, segs=12, center=(0.0, 0.21, 0.0), mat_idx=0)
add_sphere(bm, uv_layer, (0.0, 0.21, 0.440), 0.018, segs=10, rings=5, scale=(1.0, 1.0, 0.5), mat_idx=4)

# Brass rivets along cantle and skirts
for i in range(5):
    tx = -0.8 + 0.4 * i
    x = tx * 0.115
    z = 0.345 + 0.035 * (1.0 - tx * tx)
    add_sphere(bm, uv_layer, (x, -0.235, z), 0.008, segs=8, rings=4, mat_idx=4)
for side in (-1, 1):
    for y in (-0.18, 0.0, 0.18):
        add_sphere(bm, uv_layer, (side * 0.22, y, 0.145), 0.009, segs=8, rings=4, mat_idx=4)

# Stirrup straps anchored deep under the seat/skirts + D-shaped iron stirrups
for side in (-1, 1):
    strap_pts = [
        (side * 0.12, 0.02, 0.255),
        (side * 0.22, 0.02, 0.205),
        (side * 0.28, 0.02, 0.145),
        (side * 0.305, 0.02, 0.088),
    ]
    add_tube(bm, uv_layer, strap_pts, (0.007, 0.018), segs=6, samples=10, mat_idx=0)
    add_box(bm, uv_layer, (0.016, 0.038, 0.028), (side * 0.285, 0.02, 0.138), mat_idx=4)
    stirrup_pts = [
        (side * 0.305, 0.02, 0.092),
        (side * 0.305, -0.042, 0.068),
        (side * 0.305, -0.048, 0.015),
        (side * 0.305, 0.02, 0.012),
        (side * 0.305, 0.088, 0.015),
        (side * 0.305, 0.082, 0.068),
        (side * 0.305, 0.02, 0.092),
    ]
    add_tube(bm, uv_layer, stirrup_pts, 0.007, segs=8, samples=16, mat_idx=5)
    add_box(bm, uv_layer, (0.032, 0.095, 0.010), (side * 0.305, 0.02, 0.012), mat_idx=5)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
min_z = min(v.co.z for v in bm.verts)
if abs(min_z) > 1e-4:
    for v in bm.verts:
        v.co.z -= min_z
'''

def build():
    build_asset(
        out_dir=HERE,
        name="saddle",
        materials=[
            {"name": "tp_saddle_leather", "rgba": [0.42, 0.24, 0.13, 1.0], "roughness": 0.62, "tint": [0.42, 0.24, 0.13]},
            {"name": "tp_saddle_seat", "rgba": [0.58, 0.34, 0.18, 1.0], "roughness": 0.52, "tint": [0.58, 0.34, 0.18]},
            {"name": "tp_saddle_blanket", "rgba": [0.68, 0.22, 0.16, 1.0], "roughness": 0.85, "tint": [0.68, 0.22, 0.16]},
            {"name": "tp_saddle_trim", "rgba": [0.82, 0.68, 0.36, 1.0], "roughness": 0.82, "tint": [0.82, 0.68, 0.36]},
            {"name": "tp_saddle_brass", "rgba": [0.86, 0.68, 0.28, 1.0], "roughness": 0.32, "metallic": 0.85, "tint": [0.86, 0.68, 0.28]},
            {"name": "tp_saddle_iron", "rgba": [0.36, 0.37, 0.39, 1.0], "roughness": 0.45, "metallic": 0.80, "tint": [0.36, 0.37, 0.39]},
        ],
        donor_map={
            "tp_saddle_leather": "wood_dark",
            "tp_saddle_seat": "wood_dark",
            "tp_saddle_blanket": "ceramic_cream",
            "tp_saddle_trim": "ceramic_cream",
            "tp_saddle_brass": "gold_ornate",
            "tp_saddle_iron": "iron_forged",
        },
        size_units=75,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
