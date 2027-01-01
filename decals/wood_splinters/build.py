#!/usr/bin/env python3
"""Build Twilight Princess shattered wood splinters & broken crate planks."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import random
import bmesh

rng = random.Random(22)
for i in range(14):
    sx = rng.uniform(-0.38, 0.38)
    sy = rng.uniform(-0.38, 0.38)
    ln = rng.uniform(0.14, 0.36)
    w = rng.uniform(0.025, 0.065)
    add_box(bm, uv_layer, (ln, w, 0.016), (sx, sy, 0.008 + (i % 3) * 0.006), rot_z=rng.uniform(0, 3.14), mat_idx=i % 2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="wood_splinters",
        materials=[
            {"name": "tp_spln_plank", "rgba": [0.64, 0.48, 0.28, 1.0], "roughness": 0.84, "tint": [0.64, 0.48, 0.28]},
            {"name": "tp_spln_dark",  "rgba": [0.42, 0.30, 0.18, 1.0], "roughness": 0.88, "tint": [0.42, 0.30, 0.18]},
        ],
        donor_map={"tp_spln_plank": "wood_plank", "tp_spln_dark": "wood_dark"},
        size_units=85,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
