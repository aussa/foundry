#!/usr/bin/env python3
"""Build Twilight Princess wooden helmet rack holding 3 matching hollow knight helmets with real open eye-slit holes."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

for sx in (-0.42, 0.42):
    add_box(bm, uv_layer, (0.10, 0.46, 0.06), (sx, 0.0, 0.03), mat_idx=0, bevel=0.008)
    add_box(bm, uv_layer, (0.08, 0.08, 0.96), (sx, 0.0, 0.52), mat_idx=0, bevel=0.006)
add_box(bm, uv_layer, (1.06, 0.09, 0.08), (0.0, 0.0, 0.96), mat_idx=0, bevel=0.006)
add_box(bm, uv_layer, (0.86, 0.06, 0.06), (0.0, 0.0, 0.24), mat_idx=0, bevel=0.005)

def add_knight_helmet(cx, cz):
    segs = 18
    prof = [
        (0.128, 0.00), (0.136, 0.10), (0.140, 0.14), (0.142, 0.19),
        (0.132, 0.25), (0.102, 0.305), (0.052, 0.338), (0.002, 0.348),
    ]
    out_r, in_r = [], []
    for r, z in prof:
        out_r.append([bm.verts.new((cx + r * math.cos(2 * math.pi * j / segs), r * 1.08 * math.sin(2 * math.pi * j / segs), cz + z)) for j in range(segs)])
        ri = max(0.002, r - 0.016)
        zi = max(0.00, z - 0.012) if z > 0.05 else 0.0
        in_r.append([bm.verts.new((cx + ri * math.cos(2 * math.pi * j / segs), ri * 1.08 * math.sin(2 * math.pi * j / segs), cz + zi)) for j in range(segs)])
    eye_js = {12, 13, 14}
    for i in range(len(prof) - 1):
        for j in range(segs):
            jn = (j + 1) % segs
            if i == 2 and j in eye_js:
                bm.faces.new((out_r[i][j], out_r[i][jn], in_r[i][jn], in_r[i][j])).material_index = 2
                bm.faces.new((in_r[i+1][j], in_r[i+1][jn], out_r[i+1][jn], out_r[i+1][j])).material_index = 2
                continue
            bm.faces.new((out_r[i][j], out_r[i][jn], out_r[i+1][jn], out_r[i+1][j])).material_index = 1
            bm.faces.new((in_r[i][jn], in_r[i][j], in_r[i+1][j], in_r[i+1][jn])).material_index = 3
    bm.faces.new((in_r[2][12], out_r[2][12], out_r[3][12], in_r[3][12])).material_index = 2
    bm.faces.new((out_r[2][15], in_r[2][15], in_r[3][15], out_r[3][15])).material_index = 2
    connect_rings(bm, uv_layer, [out_r[0], in_r[0]], 2, flip=True)
    add_tube(bm, uv_layer, [(cx - 0.085, -0.135, cz + 0.195), (cx, -0.165, cz + 0.190), (cx + 0.085, -0.135, cz + 0.195)], [0.008, 0.014, 0.008], segs=6, samples=8, mat_idx=1)
    add_tube(bm, uv_layer, [(cx, -0.08, cz + 0.32), (cx, 0.04, cz + 0.388), (cx, 0.16, cz + 0.31)], [(0.012, 0.022), (0.016, 0.028), (0.010, 0.018)], segs=6, samples=8, mat_idx=2)

for hx in (-0.36, 0.0, 0.36):
    add_tube(bm, uv_layer, [(hx, 0.0, 0.98), (hx, 0.0, 1.24)], 0.024, segs=8, samples=2, mat_idx=0)
    add_knight_helmet(hx, 1.02)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="helmet_rack",
        materials=[
            {"name": "tp_hrk_wood",  "rgba": [0.44, 0.29, 0.17, 1.0], "roughness": 0.82, "tint": [0.44, 0.29, 0.17]},
            {"name": "tp_hrk_steel", "rgba": [0.62, 0.64, 0.68, 1.0], "roughness": 0.28, "metallic": 0.90, "tint": [0.62, 0.64, 0.68]},
            {"name": "tp_hrk_gold",  "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.88, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_hrk_in",    "rgba": [0.14, 0.14, 0.16, 1.0], "roughness": 0.85, "tint": [0.14, 0.14, 0.16]},
        ],
        donor_map={"tp_hrk_wood": "wood_dark", "tp_hrk_steel": "iron_forged", "tp_hrk_gold": "gold_ornate", "tp_hrk_in": "iron_forged"},
        size_units=145,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
