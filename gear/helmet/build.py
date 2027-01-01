#!/usr/bin/env python3
"""Build Twilight Princess hollow steel knight helmet (genuine open eye-slit through-hole, hollow interior & gold crest)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Genuinely hollow steel knight helmet with a real physical OPEN eye-slit through-hole on the front (-Y)!
segs = 18
# Profile rings: eye-slit sits between ring 2 (z=0.14) and ring 3 (z=0.19)
prof = [
    (0.128, 0.00),
    (0.136, 0.10),
    (0.140, 0.14),
    (0.142, 0.19),
    (0.132, 0.25),
    (0.102, 0.305),
    (0.052, 0.338),
    (0.002, 0.348),
]
out_rings, in_rings = [], []
for r, z in prof:
    out_rings.append([bm.verts.new((r * math.cos(2 * math.pi * j / segs), r * 1.08 * math.sin(2 * math.pi * j / segs), z)) for j in range(segs)])
    ri = max(0.002, r - 0.016)
    zi = max(0.00, z - 0.012) if z > 0.05 else 0.0
    in_rings.append([bm.verts.new((ri * math.cos(2 * math.pi * j / segs), ri * 1.08 * math.sin(2 * math.pi * j / segs), zi)) for j in range(segs)])

# Front (-Y) segments for segs=18: angle 270 deg is j = 13.5, so j in (12, 13, 14) spans the front eye opening!
eye_js = {12, 13, 14}
for i in range(len(prof) - 1):
    for j in range(segs):
        jn = (j + 1) % segs
        if i == 2 and j in eye_js:
            # Leave this band OPEN as a real physical through-hole for the eyes!
            # Cap top & bottom thickness edges of the eye slit
            bm.faces.new((out_rings[i][j], out_rings[i][jn], in_rings[i][jn], in_rings[i][j])).material_index = 1
            bm.faces.new((in_rings[i+1][j], in_rings[i+1][jn], out_rings[i+1][jn], out_rings[i+1][j])).material_index = 1
            continue
        f_out = bm.faces.new((out_rings[i][j], out_rings[i][jn], out_rings[i+1][jn], out_rings[i+1][j]))
        f_out.material_index = 0
        f_in = bm.faces.new((in_rings[i][jn], in_rings[i][j], in_rings[i+1][j], in_rings[i+1][jn]))
        f_in.material_index = 2

# Cap left & right vertical thickness edges of the eye slit (j=12 and j=15)
bm.faces.new((in_rings[2][12], out_rings[2][12], out_rings[3][12], in_rings[3][12])).material_index = 1
bm.faces.new((out_rings[2][15], in_rings[2][15], in_rings[3][15], out_rings[3][15])).material_index = 1

# Connect bottom rim (leaving the bottom genuinely hollow!)
connect_rings(bm, uv_layer, [out_rings[0], in_rings[0]], 1, flip=True)

# Brow visor lip just above the open eye slit + gold crest ridge over crown
add_tube(bm, uv_layer, [(-0.085, -0.135, 0.195), (0.0, -0.165, 0.190), (0.085, -0.135, 0.195)], [0.008, 0.014, 0.008], segs=6, samples=8, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, -0.08, 0.32), (0.0, 0.04, 0.388), (0.0, 0.16, 0.31)], [(0.012, 0.022), (0.016, 0.028), (0.010, 0.018)], segs=6, samples=8, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="helmet",
        materials=[
            {"name": "tp_hlm_steel", "rgba": [0.62, 0.64, 0.68, 1.0], "roughness": 0.28, "metallic": 0.90, "tint": [0.62, 0.64, 0.68]},
            {"name": "tp_hlm_gold",  "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.88, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_hlm_in",    "rgba": [0.14, 0.14, 0.16, 1.0], "roughness": 0.85, "tint": [0.14, 0.14, 0.16]},
        ],
        donor_map={"tp_hlm_steel": "iron_forged", "tp_hlm_gold": "gold_ornate", "tp_hlm_in": "iron_forged"},
        size_units=40,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
