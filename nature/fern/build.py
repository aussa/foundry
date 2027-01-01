#!/usr/bin/env python3
"""Build Twilight Princess radial forest fern (11 arching tapered 3D fern fronds radiating from a central crown)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Central soil/root crown
add_sphere(bm, uv_layer, (0.0, 0.0, 0.03), 0.075, segs=8, rings=4, scale=(1.0, 1.0, 0.5), mat_idx=1)

# 11 arching 3D fern fronds in 2 tiers
for i in range(11):
    a = (i / 11.0) * 2.0 * math.pi + (i % 2) * 0.18
    ca, sa = math.cos(a), math.sin(a)
    outer = i % 2 == 0
    ln = 0.54 if outer else 0.38
    h = 0.24 if outer else 0.32
    pts = [
        (0.0, 0.0, 0.03),
        (ln * 0.35 * ca, ln * 0.35 * sa, h * 0.85),
        (ln * 0.72 * ca, ln * 0.72 * sa, h),
        (ln * ca, ln * sa, h * 0.45),
    ]
    add_tube(bm, uv_layer, pts, [(0.008, 0.025), (0.008, 0.085), (0.006, 0.065), (0.002, 0.008)], segs=5, samples=6, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="fern",
        materials=[
            {"name": "tp_fern_leaf", "rgba": [0.28, 0.54, 0.20, 1.0], "roughness": 0.84, "tint": [0.28, 0.54, 0.20]},
            {"name": "tp_fern_base", "rgba": [0.34, 0.24, 0.16, 1.0], "roughness": 0.92, "tint": [0.34, 0.24, 0.16]},
        ],
        donor_map={"tp_fern_leaf": "foliage_green", "tp_fern_base": "wood_dark"},
        size_units=110,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
