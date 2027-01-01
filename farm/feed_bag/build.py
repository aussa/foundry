#!/usr/bin/env python3
"""Build Twilight Princess burlap feed bag (detailed grain sack with corner ears, sewn patch, rope bow & golden grain)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Plump burlap grain sack with vertical fabric folds, side seam ribs, stitched corner ears,
# sewn burlap repair patch, triple-wrap twisted rope cinch with bow, and golden grain peeking out top!
segs = 22
rings = []
profile_pts = [
    (0.00, 0.20, 0.16, 0.006, 0),
    (0.05, 0.25, 0.20, 0.009, 0),
    (0.13, 0.27, 0.22, 0.011, 0),
    (0.22, 0.26, 0.215, 0.011, 0),
    (0.29, 0.245, 0.20, 0.010, 1),  # painted farm stripe band
    (0.35, 0.23, 0.19, 0.010, 1),
    (0.41, 0.21, 0.175, 0.011, 0),
    (0.48, 0.175, 0.15, 0.012, 0),
    (0.535, 0.120, 0.105, 0.010, 0),
    (0.575, 0.088, 0.080, 0.008, 0), # cinched neck
    (0.615, 0.115, 0.105, 0.014, 0), # flared collar
    (0.665, 0.155, 0.140, 0.022, 0), # ruffled open lip
]

for iz, (z, rx, ry, ruff, _) in enumerate(profile_pts):
    ring = []
    lean_x = 0.016 * math.sin(z * 4.2)
    lean_y = -0.010 * (z / 0.665) ** 1.4
    for j in range(segs):
        ang = (j / segs) * 2.0 * math.pi
        wave = ruff * (math.sin(ang * 6.0 + iz * 0.35) + 0.45 * math.cos(ang * 3.0))
        # Subtle side-seam ridge along ±X
        seam = 0.008 * (abs(math.cos(ang)) ** 6)
        x = (rx + wave + seam) * math.cos(ang) + lean_x
        y = (ry + wave) * math.sin(ang) + lean_y
        dz = 0.010 * math.sin(ang * 5.0) if iz >= len(profile_pts) - 2 else 0.0
        ring.append(bm.verts.new((x, y, max(0.0, z + dz))))
    rings.append(ring)

for i in range(len(rings) - 1):
    mat = profile_pts[i][4]
    r0, r1 = rings[i], rings[i + 1]
    for j in range(segs):
        jn = (j + 1) % segs
        bm.faces.new((r0[j], r0[jn], r1[jn], r1[j])).material_index = mat

bot_c = bm.verts.new((0.0, 0.0, 0.0))
for j in range(segs):
    jn = (j + 1) % segs
    bm.faces.new((bot_c, rings[0][jn], rings[0][j])).material_index = 0

# Hollow inner collar leading down to a brimming golden grain mound!
top_in_ring = [
    bm.verts.new((0.105 * math.cos((j / segs) * 2.0 * math.pi) + 0.012,
                  0.095 * math.sin((j / segs) * 2.0 * math.pi) - 0.009, 0.605))
    for j in range(segs)
]
for j in range(segs):
    jn = (j + 1) % segs
    bm.faces.new((rings[-1][j], rings[-1][jn], top_in_ring[jn], top_in_ring[j])).material_index = 0

# Golden grain mound visible inside the open ruffled top
grain_prof = [(0.108, 0.595), (0.092, 0.625), (0.055, 0.648), (0.002, 0.658)]
add_lathe(bm, uv_layer, grain_prof, segs=14, center=(0.012, -0.009, 0.0), mat_idx=3)

# Two classic pinched burlap bottom corner "ears" at ±X
for side in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(side * 0.21, 0.0, 0.045), (side * 0.275, 0.0, 0.032), (side * 0.305, 0.0, 0.018)], [0.036, 0.022, 0.008], segs=7, samples=4, mat_idx=0)

# Sewn burlap repair patch on the front-right belly
add_box(bm, uv_layer, (0.11, 0.012, 0.095), (0.08, -0.208, 0.21), rot_z=0.35, mat_idx=2, bevel=0.003)

# Triple-wrap twine cord around cinched neck + bow loops + dangling tails
for wrap_z in (0.562, 0.576, 0.590):
    cord_pts = [
        (0.095 * math.cos((j / 16) * 2.0 * math.pi) + 0.014,
         0.088 * math.sin((j / 16) * 2.0 * math.pi) - 0.009, wrap_z)
        for j in range(17)
    ]
    add_tube(bm, uv_layer, cord_pts, 0.0085, segs=6, samples=16, mat_idx=2)

add_sphere(bm, uv_layer, (0.014, -0.098, 0.576), 0.016, segs=8, rings=4, mat_idx=2)
# Bow loops
for side in (-1.0, 1.0):
    loop_pts = [
        (0.014, -0.098, 0.576),
        (0.014 + side * 0.045, -0.125, 0.598),
        (0.014 + side * 0.062, -0.132, 0.572),
        (0.014 + side * 0.038, -0.118, 0.558),
        (0.014, -0.098, 0.576),
    ]
    add_tube(bm, uv_layer, loop_pts, 0.0065, segs=5, samples=10, mat_idx=2)
# Dangling tails
add_tube(bm, uv_layer, [(0.014, -0.098, 0.576), (-0.015, -0.128, 0.52), (-0.038, -0.148, 0.45)], 0.006, segs=6, samples=6, mat_idx=2)
add_tube(bm, uv_layer, [(0.014, -0.098, 0.576), (0.044, -0.130, 0.51), (0.062, -0.152, 0.44)], 0.006, segs=6, samples=6, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="feed_bag",
        materials=[
            {"name": "tp_feed_burlap", "rgba": [0.72, 0.60, 0.42, 1.0], "roughness": 0.90, "tint": [0.72, 0.60, 0.42]},
            {"name": "tp_feed_stripe", "rgba": [0.54, 0.26, 0.16, 1.0], "roughness": 0.88, "tint": [0.54, 0.26, 0.16]},
            {"name": "tp_feed_twine",  "rgba": [0.58, 0.44, 0.25, 1.0], "roughness": 0.86, "tint": [0.58, 0.44, 0.25]},
            {"name": "tp_feed_grain",  "rgba": [0.88, 0.74, 0.34, 1.0], "roughness": 0.88, "tint": [0.90, 0.76, 0.34]},
        ],
        donor_map={
            "tp_feed_burlap": "ceramic_cream",
            "tp_feed_stripe": "ceramic_cream",
            "tp_feed_twine":  "wood_dark",
            "tp_feed_grain":  "wood_plank",
        },
        size_units=75,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
