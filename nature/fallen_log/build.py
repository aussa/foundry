#!/usr/bin/env python3
"""Build Twilight Princess mossy hollow fallen log (hollow bark trunk, broken branch stub & moss patches)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Hollow fallen trunk lying along X (-0.95 to +0.95, radius 0.24m)
segs = 14
r_out, r_in = 0.24, 0.17
rings_o, rings_i = [], []
for ix, x in enumerate((-0.95, -0.35, 0.35, 0.95)):
    dy = 0.04 * math.sin(ix * 1.1)
    rings_o.append([bm.verts.new((x, dy + r_out * math.cos(2 * math.pi * j / segs), 0.23 + r_out * math.sin(2 * math.pi * j / segs))) for j in range(segs)])
    rings_i.append([bm.verts.new((x, dy + r_in  * math.cos(2 * math.pi * j / segs), 0.23 + r_in  * math.sin(2 * math.pi * j / segs))) for j in range(segs)])

connect_rings(bm, uv_layer, rings_o, 0, u_fn=2.5)
connect_rings(bm, uv_layer, rings_i, 1, u_fn=2.0, flip=True)
# Connect hollow rims at both ends
for ro, ri, fl in [(rings_o[0], rings_i[0], False), (rings_o[-1], rings_i[-1], True)]:
    connect_rings(bm, uv_layer, [ro, ri], 1, flip=fl)

# Broken branch stub (clean hollow bark trunk without leaf/moss bumps)
add_tube(bm, uv_layer, [(0.15, 0.10, 0.36), (0.28, 0.26, 0.56)], [0.075, 0.045], segs=7, samples=3, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="fallen_log",
        materials=[
            {"name": "tp_flog_bark", "rgba": [0.36, 0.26, 0.16, 1.0], "roughness": 0.90, "tint": [0.36, 0.26, 0.16]},
            {"name": "tp_flog_in",   "rgba": [0.54, 0.40, 0.25, 1.0], "roughness": 0.88, "tint": [0.54, 0.40, 0.25]},
            {"name": "tp_flog_moss", "rgba": [0.32, 0.48, 0.22, 1.0], "roughness": 0.92, "tint": [0.32, 0.48, 0.22]},
        ],
        donor_map={"tp_flog_bark": "wood_dark", "tp_flog_in": "wood_plank", "tp_flog_moss": "foliage_green"},
        size_units=195,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
