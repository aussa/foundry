#!/usr/bin/env python3
"""Build Twilight Princess anatomical steel knight breastplate (flattened contoured cuirass with central keel, fauld lames & straps)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Anatomical medieval steel cuirass (flattened front-to-back oval, central vertical keel ridge, sculpted chest & fauld lames)
segs = 20
levels = [
    (0.00, 0.215, 0.135, 0.012),  # flared bottom fauld hem
    (0.09, 0.190, 0.122, 0.014),  # lower waist lame
    (0.18, 0.172, 0.115, 0.018),  # pinched waist
    (0.32, 0.215, 0.148, 0.032),  # broad sculpted chest with prominent keel
    (0.44, 0.228, 0.142, 0.026),  # upper pectorals
    (0.54, 0.175, 0.112, 0.014),  # collarbone neck opening
]

out_rings, in_rings = [], []
for z, rx, ry, keel in levels:
    o_r, i_r = [], []
    for j in range(segs):
        a = (j / segs) * 2.0 * math.pi
        ca, sa = math.cos(a), math.sin(a)
        # Pronounced front (-Y) central keel ridge
        front_keel = keel * max(0.0, -sa) ** 3
        ox = rx * ca
        oy = ry * sa - front_keel
        o_r.append(bm.verts.new((ox, oy, z)))
        i_r.append(bm.verts.new((ox * 0.88, oy * 0.84, z)))
    out_rings.append(o_r)
    in_rings.append(i_r)

connect_rings(bm, uv_layer, out_rings, 0, u_fn=2.0)
connect_rings(bm, uv_layer, in_rings, 0, u_fn=2.0, flip=True)
connect_rings(bm, uv_layer, [out_rings[0], in_rings[0]], 1, flip=True)
connect_rings(bm, uv_layer, [out_rings[-1], in_rings[-1]], 1, flip=False)

# Gold decorative waist belt band & central Hyrule crest relief on chest
add_lathe(bm, uv_layer, [(0.178, 0.165), (0.178, 0.195)], segs=20, scale_y=0.68, mat_idx=1, cap_bot=False, cap_top=False)
add_box(bm, uv_layer, (0.095, 0.022, 0.095), (0.0, -0.172, 0.36), mat_idx=1, bevel=0.005)

# Articulated leather shoulder straps with brass buckles
for sx in (-0.125, 0.125):
    add_tube(bm, uv_layer, [(sx, -0.10, 0.51), (sx, 0.0, 0.595), (sx, 0.10, 0.51)], (0.012, 0.032), segs=6, samples=8, mat_idx=2)
    add_box(bm, uv_layer, (0.044, 0.022, 0.032), (sx, -0.115, 0.49), mat_idx=1, bevel=0.004)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="breastplate",
        materials=[
            {"name": "tp_brst_steel",   "rgba": [0.62, 0.64, 0.68, 1.0], "roughness": 0.28, "metallic": 0.90, "tint": [0.62, 0.64, 0.68]},
            {"name": "tp_brst_gold",    "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.88, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_brst_leather", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.70, "tint": [0.36, 0.22, 0.12]},
        ],
        donor_map={"tp_brst_steel": "iron_forged", "tp_brst_gold": "gold_ornate", "tp_brst_leather": "wood_dark"},
        size_units=62,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
