#!/usr/bin/env python3
"""Build Twilight Princess hollow royal knight pavilion tent (open entrance, double-sided canvas walls, center pole & guy ropes)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Genuinely hollow octagonal striped royal/knight pavilion tent (2.5m diameter, 2.75m tall)
segs = 16
r_out = 1.24
r_in = 1.20

# 1. Double-sided hollow octagonal walls (z = 0..1.52) with genuinely OPEN entrance at -Y (j in (11, 12))
out_bot = [bm.verts.new((r_out * math.cos(2 * math.pi * j / segs), r_out * math.sin(2 * math.pi * j / segs), 0.0)) for j in range(segs)]
out_top = [bm.verts.new((r_out * math.cos(2 * math.pi * j / segs), r_out * math.sin(2 * math.pi * j / segs), 1.52)) for j in range(segs)]
in_bot  = [bm.verts.new((r_in  * math.cos(2 * math.pi * j / segs), r_in  * math.sin(2 * math.pi * j / segs), 0.0)) for j in range(segs)]
in_top  = [bm.verts.new((r_in  * math.cos(2 * math.pi * j / segs), r_in  * math.sin(2 * math.pi * j / segs), 1.52)) for j in range(segs)]

for j in range(segs):
    if j in (11, 12):
        continue  # Leave front entrance genuinely OPEN!
    jn = (j + 1) % segs
    mat = 0 if j % 2 == 0 else 1
    bm.faces.new((out_bot[j], out_bot[jn], out_top[jn], out_top[j])).material_index = mat
    bm.faces.new((in_bot[jn], in_bot[j], in_top[j], in_top[jn])).material_index = mat
    # Cap doorway vertical edges
    if j == 10:
        bm.faces.new((out_bot[jn], in_bot[jn], in_top[jn], out_top[jn])).material_index = mat
    if j == 13:
        bm.faces.new((in_bot[j], out_bot[j], out_top[j], in_top[j])).material_index = mat

# 2. Hollow double-sided conical striped pavilion roof (z = 1.52..2.52)
roof_levels = [(1.52, 1.32, 1.26), (1.85, 0.92, 0.87), (2.20, 0.48, 0.44), (2.52, 0.04, 0.02)]
rings_ro, rings_ri = [], []
for z, ro, ri in roof_levels:
    rings_ro.append([bm.verts.new((ro * math.cos(2 * math.pi * j / segs), ro * math.sin(2 * math.pi * j / segs), z)) for j in range(segs)])
    rings_ri.append([bm.verts.new((ri * math.cos(2 * math.pi * j / segs), ri * math.sin(2 * math.pi * j / segs), z - 0.02)) for j in range(segs)])

for i in range(len(roof_levels) - 1):
    for j in range(segs):
        jn = (j + 1) % segs
        mat = 0 if j % 2 == 0 else 1
        bm.faces.new((rings_ro[i][j], rings_ro[i][jn], rings_ro[i+1][jn], rings_ro[i+1][j])).material_index = mat
        bm.faces.new((rings_ri[i][jn], rings_ri[i][j], rings_ri[i+1][j], rings_ri[i+1][jn])).material_index = mat

# Gold trim valance band around the eave
add_lathe(bm, uv_layer, [(1.33, 1.46), (1.33, 1.54)], segs=16, mat_idx=2, cap_bot=False, cap_top=False)

# 3. Wooden center tent pole visible inside the hollow pavilion + interior floor carpet
add_tube(bm, uv_layer, [(0.0, 0.0, 0.0), (0.0, 0.0, 2.86)], [0.045, 0.024], segs=8, samples=3, mat_idx=3)
add_lathe(bm, uv_layer, [(0.002, 0.015), (0.95, 0.015), (0.95, 0.0)], segs=16, mat_idx=1, cap_bot=True, cap_top=True)

# Gold finial & fluttering royal pennant at peak
add_sphere(bm, uv_layer, (0.0, 0.0, 2.56), 0.055, segs=10, rings=5, mat_idx=2)
p0, p1, p2 = bm.verts.new((0.0, 0.0, 2.84)), bm.verts.new((0.0, 0.0, 2.66)), bm.verts.new((0.42, 0.04, 2.75))
bm.faces.new((p0, p1, p2)).material_index = 1

# 4. 8 guy ropes & wooden pegs around the perimeter
for k in range(8):
    a = (k / 8.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(1.28 * ca, 1.28 * sa, 1.50), (1.65 * ca, 1.65 * sa, 0.02)], 0.009, segs=4, samples=2, mat_idx=3)
    add_tube(bm, uv_layer, [(1.65 * ca, 1.65 * sa, 0.0), (1.68 * ca, 1.68 * sa, 0.14)], [0.014, 0.010], segs=5, samples=2, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="tent_pavilion",
        materials=[
            {"name": "tp_pav_cream", "rgba": [0.88, 0.84, 0.74, 1.0], "roughness": 0.85, "tint": [0.88, 0.84, 0.74]},
            {"name": "tp_pav_red",   "rgba": [0.68, 0.18, 0.16, 1.0], "roughness": 0.82, "tint": [0.68, 0.18, 0.16]},
            {"name": "tp_pav_gold",  "rgba": [0.86, 0.68, 0.24, 1.0], "roughness": 0.32, "metallic": 0.85, "tint": [0.86, 0.68, 0.24]},
            {"name": "tp_pav_rope",  "rgba": [0.50, 0.36, 0.20, 1.0], "roughness": 0.88, "tint": [0.50, 0.36, 0.20]},
        ],
        donor_map={
            "tp_pav_cream": "ceramic_cream",
            "tp_pav_red":   "ceramic_cream",
            "tp_pav_gold":  "gold_ornate",
            "tp_pav_rope":  "wood_dark",
        },
        size_units=290,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
