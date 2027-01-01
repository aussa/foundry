#!/usr/bin/env python3
"""Build Twilight Princess open fish barrel (hollow barrel filled wall-to-wall with a natural heaped bed of fish)."""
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

# 1. Hollow open-top coopered wooden barrel (z = 0 to 0.78m, inner rim radius ~ 0.227)
outer_prof = [(0.24, 0.00), (0.28, 0.16), (0.31, 0.39), (0.285, 0.62), (0.255, 0.78)]
add_hollow_lathe(bm, uv_layer, outer_prof, wall_thickness=0.028, floor_z=0.68, segs=18, mat_idx=0)

for hz, hr in [(0.08, 0.264), (0.26, 0.304), (0.52, 0.302), (0.71, 0.270)]:
    add_lathe(bm, uv_layer, [(hr, hz - 0.018), (hr, hz + 0.018)], segs=18, mat_idx=1, cap_bot=False, cap_top=False)

# Crushed ice / packed fish bed filling the entire barrel mouth wall-to-wall (r = 0.226 at z = 0.71)
add_lathe(bm, uv_layer, [(0.226, 0.70), (0.19, 0.735), (0.10, 0.755), (0.002, 0.762)], segs=16, mat_idx=3, cap_bot=False, cap_top=True)

def add_fish(cx, cy, cz, yaw, pitch, scale=1.0, mat_idx=2):
    m = Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(pitch, 4, 'Y')
    base = Vector((cx, cy, cz))
    body_pts = [(0.15, 0.0, 0.0), (0.08, 0.0, 0.0), (0.0, 0.0, 0.0), (-0.08, 0.0, 0.0), (-0.13, 0.0, 0.0)]
    w_pts = [base + (m @ (Vector(p) * scale)) for p in body_pts]
    radii = [
        (0.012 * scale, 0.009 * scale), (0.042 * scale, 0.026 * scale),
        (0.048 * scale, 0.028 * scale), (0.030 * scale, 0.018 * scale), (0.013 * scale, 0.009 * scale),
    ]
    add_tube(bm, uv_layer, w_pts, radii, segs=7, samples=6, mat_idx=mat_idx)
    for sz in (-0.040, 0.040):
        p0 = base + (m @ (Vector((-0.12, 0.0, 0.0)) * scale))
        p1 = base + (m @ (Vector((-0.19, 0.0, sz)) * scale))
        add_tube(bm, uv_layer, [p0, p1], [0.013 * scale, 0.004 * scale], segs=4, samples=2, mat_idx=3)

# 2. Outer ring of 12 fish lying tangentially right against the inner barrel wall (r = 0.165) — zero gap!
for i in range(12):
    a = (i / 12.0) * 2.0 * math.pi
    r = 0.162
    cx, cy = r * math.cos(a), r * math.sin(a)
    # Tangential yaw (a + pi/2) + slight natural pitch so fish nestle flush against the staves
    add_fish(cx, cy, 0.74 + (i % 2) * 0.018, a + math.pi * 0.5 + 0.18, -0.22 - (i % 3) * 0.12, 0.88, 2 if i % 2 == 0 else 3)

# 3. Middle & top heaped cluster of 8 fish mounded across the center
for i in range(8):
    a = (i / 8.0) * 2.0 * math.pi + 0.3
    r = 0.075 if i < 6 else 0.02
    cx, cy = r * math.cos(a), r * math.sin(a)
    add_fish(cx, cy, 0.775 + (0.032 if i >= 6 else (i % 2) * 0.015), a + 1.1, -0.35 - (i % 2) * 0.25, 0.92, 2 if i % 2 == 0 else 3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="fish_barrel",
        materials=[
            {"name": "tp_fbar_wood",   "rgba": [0.48, 0.33, 0.19, 1.0], "roughness": 0.84, "tint": [0.48, 0.33, 0.19]},
            {"name": "tp_fbar_iron",   "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.45, "metallic": 0.85, "tint": [0.24, 0.25, 0.28]},
            {"name": "tp_fbar_fish",   "rgba": [0.56, 0.68, 0.76, 1.0], "roughness": 0.35, "tint": [0.56, 0.68, 0.76]},
            {"name": "tp_fbar_fish_b", "rgba": [0.42, 0.56, 0.66, 1.0], "roughness": 0.38, "tint": [0.42, 0.56, 0.66]},
        ],
        donor_map={
            "tp_fbar_wood":   "wood_dark",
            "tp_fbar_iron":   "iron_forged",
            "tp_fbar_fish":   "ceramic_cream",
            "tp_fbar_fish_b": "ceramic_cream",
        },
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
