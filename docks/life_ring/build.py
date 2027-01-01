#!/usr/bin/env python3
"""Build Twilight Princess nautical life ring (painted canvas torus, 4 strap bands & festooned perimeter grab-rope)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

R, r_tube = 0.255, 0.082
n_major, n_minor = 32, 12

rings = []
for i in range(n_major):
    a = (i / n_major) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    rings.append([
        bm.verts.new(((R + r_tube * math.cos(2 * math.pi * j / n_minor)) * ca,
                      (R + r_tube * math.cos(2 * math.pi * j / n_minor)) * sa,
                      r_tube + r_tube * math.sin(2 * math.pi * j / n_minor)))
        for j in range(n_minor)
    ])

for i in range(n_major):
    inext = (i + 1) % n_major
    mat = 1 if ((i + 1) % 8) < 2 else 0
    for j in range(n_minor):
        jnext = (j + 1) % n_minor
        bm.faces.new((rings[i][j], rings[inext][j], rings[inext][jnext], rings[i][jnext])).material_index = mat

for k in range(4):
    a = k * math.pi * 0.5
    ca, sa = math.cos(a), math.sin(a)
    strap_pts = [
        ((R + (r_tube + 0.008) * math.cos(2 * math.pi * j / 12)) * ca,
         (R + (r_tube + 0.008) * math.cos(2 * math.pi * j / 12)) * sa,
         r_tube + (r_tube + 0.008) * math.sin(2 * math.pi * j / 12))
        for j in range(13)
    ]
    add_tube(bm, uv_layer, strap_pts, 0.012, segs=6, samples=12, mat_idx=2)

rope_pts = [
    ((R + r_tube + 0.012 + 0.045 * abs(math.sin(2 * math.pi * i / 32 * 2.0))) * math.cos(2 * math.pi * i / 32),
     (R + r_tube + 0.012 + 0.045 * abs(math.sin(2 * math.pi * i / 32 * 2.0))) * math.sin(2 * math.pi * i / 32),
     r_tube)
    for i in range(33)
]
add_tube(bm, uv_layer, rope_pts, 0.012, segs=6, samples=32, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="life_ring",
        materials=[
            {"name": "tp_life_cream", "rgba": [0.88, 0.84, 0.74, 1.0], "roughness": 0.78, "tint": [0.88, 0.84, 0.74]},
            {"name": "tp_life_red",   "rgba": [0.74, 0.20, 0.16, 1.0], "roughness": 0.75, "tint": [0.74, 0.20, 0.16]},
            {"name": "tp_life_strap", "rgba": [0.36, 0.24, 0.15, 1.0], "roughness": 0.72, "tint": [0.36, 0.24, 0.15]},
            {"name": "tp_life_rope",  "rgba": [0.70, 0.58, 0.36, 1.0], "roughness": 0.88, "tint": [0.70, 0.58, 0.36]},
        ],
        donor_map={
            "tp_life_cream": "ceramic_cream",
            "tp_life_red":   "ceramic_cream",
            "tp_life_strap": "wood_dark",
            "tp_life_rope":  "wood_plank",
        },
        size_units=75,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
