#!/usr/bin/env python3
"""Build Twilight Princess swaying aquatic kelp/seaweed (cluster of undulating ribbon fronds anchored to a pebble)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

add_sphere(bm, uv_layer, (0.0, 0.0, 0.05), 0.14, segs=8, rings=4, scale=(1.2, 1.0, 0.5), mat_idx=1)

for i in range(6):
    a = (i / 6.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    h = 1.05 + (i % 3) * 0.22
    pts = [
        (0.04 * ca, 0.04 * sa, 0.05),
        (0.10 * ca + 0.06, 0.10 * sa, h * 0.35),
        (0.14 * ca - 0.05, 0.14 * sa + 0.04, h * 0.70),
        (0.18 * ca + 0.04, 0.18 * sa - 0.03, h),
    ]
    add_tube(bm, uv_layer, pts, [(0.008, 0.036), (0.008, 0.052), (0.006, 0.044), (0.002, 0.008)], segs=5, samples=10, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="seaweed",
        materials=[
            {"name": "tp_swd_kelp", "rgba": [0.18, 0.44, 0.24, 1.0], "roughness": 0.62, "tint": [0.18, 0.44, 0.24]},
            {"name": "tp_swd_rock", "rgba": [0.40, 0.42, 0.40, 1.0], "roughness": 0.90, "tint": [0.40, 0.42, 0.40]},
        ],
        donor_map={"tp_swd_kelp": "foliage_green", "tp_swd_rock": "stone_dark"},
        size_units=150,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
