#!/usr/bin/env python3
"""Build Twilight Princess scattered gold coin pile (32 individual gold coins & small stacks scattered naturally)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import random
import bmesh

rng = random.Random(91)
for i in range(32):
    a = rng.uniform(0, 2.0 * math.pi)
    r = rng.uniform(0.0, 0.16)
    cx, cy = r * math.cos(a), r * math.sin(a)
    stack = rng.choice([1, 1, 1, 2, 3, 4]) if r < 0.08 else 1
    for k in range(stack):
        add_lathe(bm, uv_layer, [(0.020, k * 0.006), (0.020, (k + 1) * 0.006)], segs=10, center=(cx + k * 0.002, cy, 0.0), mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="coin_pile",
        materials=[
            {"name": "tp_coin_gold", "rgba": [0.94, 0.76, 0.22, 1.0], "roughness": 0.24, "metallic": 0.94, "tint": [0.94, 0.76, 0.22]},
        ],
        donor_map={"tp_coin_gold": "gold_ornate"},
        size_units=36,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
