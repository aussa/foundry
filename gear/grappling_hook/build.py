#!/usr/bin/env python3
"""Build Twilight Princess forged-iron multi-prong grappling hook (central shank, 4 barbed flukes & rope eyelet)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# 4-prong forged-iron grappling hook standing upright (0.38m tall)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.03), (0.0, 0.0, 0.30)], [0.022, 0.016], segs=8, samples=3, mat_idx=0)
# Top rope eyelet ring
ring_pts = [(0.036 * math.cos(2 * math.pi * j / 12), 0.0, 0.33 + 0.036 * math.sin(2 * math.pi * j / 12)) for j in range(13)]
add_tube(bm, uv_layer, ring_pts, 0.010, segs=6, samples=12, mat_idx=0)
# 4 curved pointed grapple prongs
for i in range(4):
    a = i * math.pi * 0.5
    ca, sa = math.cos(a), math.sin(a)
    pts = [(0.0, 0.0, 0.03), (0.08 * ca, 0.08 * sa, 0.02), (0.14 * ca, 0.14 * sa, 0.09), (0.16 * ca, 0.16 * sa, 0.18)]
    add_tube(bm, uv_layer, pts, [0.016, 0.014, 0.011, 0.003], segs=6, samples=8, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="grappling_hook",
        materials=[
            {"name": "tp_grap_iron", "rgba": [0.28, 0.30, 0.34, 1.0], "roughness": 0.42, "metallic": 0.88, "tint": [0.28, 0.30, 0.34]},
        ],
        donor_map={"tp_grap_iron": "iron_forged"},
        size_units=40,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
