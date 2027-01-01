#!/usr/bin/env python3
"""Build Twilight Princess organic forest moss patch decal for stone & ruins."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

for cx, cy, rx, ry, h in [
    ( 0.00,  0.00, 0.36, 0.28, 0.035),
    (-0.24,  0.14, 0.22, 0.18, 0.028),
    ( 0.26, -0.10, 0.24, 0.19, 0.030),
    ( 0.08,  0.22, 0.18, 0.16, 0.024),
]:
    add_sphere(bm, uv_layer, (cx, cy, h * 0.4), rx, segs=10, rings=4, scale=(1.0, ry / rx, h / rx), mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="moss_patch",
        materials=[
            {"name": "tp_moss_green", "rgba": [0.28, 0.46, 0.20, 1.0], "roughness": 0.94, "tint": [0.28, 0.46, 0.20]},
        ],
        donor_map={"tp_moss_green": "foliage_green"},
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
