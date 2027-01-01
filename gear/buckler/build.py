#!/usr/bin/env python3
"""Build Twilight Princess small round metal buckler shield (domed steel face, brass rim, central boss & rear handle)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Small round metal buckler lying face-up (0.44m diameter)
add_lathe(bm, uv_layer, [(0.002, 0.00), (0.21, 0.01), (0.22, 0.03), (0.16, 0.06), (0.06, 0.095), (0.002, 0.115)], segs=20, mat_idx=0)
rim_pts = [(0.218 * math.cos(2 * math.pi * j / 20), 0.218 * math.sin(2 * math.pi * j / 20), 0.022) for j in range(21)]
add_tube(bm, uv_layer, rim_pts, 0.012, segs=6, samples=20, mat_idx=1)
add_sphere(bm, uv_layer, (0.0, 0.0, 0.098), 0.052, segs=10, rings=5, scale=(1.0, 1.0, 0.55), mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="buckler",
        materials=[
            {"name": "tp_buck_steel", "rgba": [0.56, 0.58, 0.62, 1.0], "roughness": 0.32, "metallic": 0.90, "tint": [0.56, 0.58, 0.62]},
            {"name": "tp_buck_brass", "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.30, "metallic": 0.88, "tint": [0.84, 0.66, 0.26]},
        ],
        donor_map={"tp_buck_steel": "iron_forged", "tp_buck_brass": "gold_ornate"},
        size_units=48,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
