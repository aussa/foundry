#!/usr/bin/env python3
"""Build Twilight Princess broken pottery shards (scattered curved terracotta pot fragments & broken rim pieces)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import random
import bmesh

rng = random.Random(14)
for i in range(14):
    sx = rng.uniform(-0.34, 0.34)
    sy = rng.uniform(-0.34, 0.34)
    w = rng.uniform(0.06, 0.14)
    d = rng.uniform(0.05, 0.11)
    add_box(bm, uv_layer, (w, d, 0.014), (sx, sy, 0.008), rot_z=rng.uniform(0, 3.14), mat_idx=i % 2, bevel=0.003)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="pottery_shards",
        materials=[
            {"name": "tp_shrd_clay", "rgba": [0.68, 0.42, 0.26, 1.0], "roughness": 0.80, "tint": [0.68, 0.42, 0.26]},
            {"name": "tp_shrd_in",   "rgba": [0.52, 0.32, 0.20, 1.0], "roughness": 0.86, "tint": [0.52, 0.32, 0.20]},
        ],
        donor_map={"tp_shrd_clay": "ceramic_cream", "tp_shrd_in": "ceramic_cream"},
        size_units=75,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
