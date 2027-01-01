#!/usr/bin/env python3
"""Build Twilight Princess flat floor/wall masonry fracture crack decal."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

branches = [
    [(0.0, 0.0), (-0.18, 0.22), (-0.38, 0.46)],
    [(0.0, 0.0), ( 0.22, 0.18), ( 0.46, 0.36)],
    [(0.0, 0.0), (-0.16, -0.24), (-0.34, -0.44)],
    [(0.0, 0.0), ( 0.20, -0.20), ( 0.42, -0.40)],
    [(-0.18, 0.22), (0.04, 0.40)],
]
for line in branches:
    pts = [(x, y, 0.008) for x, y in line]
    add_tube(bm, uv_layer, pts, [0.022, 0.014, 0.004][:len(pts)], segs=4, samples=len(pts) * 2, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="crack_decal",
        materials=[
            {"name": "tp_crkd_dark", "rgba": [0.10, 0.10, 0.11, 1.0], "roughness": 0.96, "tint": [0.10, 0.10, 0.11]},
        ],
        donor_map={"tp_crkd_dark": "stone_dark"},
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
