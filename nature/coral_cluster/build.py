#!/usr/bin/env python3
"""Build Twilight Princess branching underwater coral cluster (rocky reef base with staghorn coral branches)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Reef rock base
add_sphere(bm, uv_layer, (0.0, 0.0, 0.08), 0.28, segs=10, rings=5, scale=(1.2, 1.0, 0.45), mat_idx=2)

# 6 main branching staghorn coral limbs radiating upward
for i in range(6):
    a = (i / 6.0) * 2.0 * math.pi + 0.2
    ca, sa = math.cos(a), math.sin(a)
    mat = 0 if i % 2 == 0 else 1
    p0 = (0.06 * ca, 0.06 * sa, 0.10)
    p1 = (0.20 * ca, 0.20 * sa, 0.34)
    p2 = (0.34 * ca, 0.34 * sa, 0.62 + (i % 2) * 0.12)
    add_tube(bm, uv_layer, [p0, p1, p2], [0.055, 0.042, 0.022], segs=7, samples=6, mat_idx=mat)
    add_sphere(bm, uv_layer, p2, 0.024, segs=6, rings=4, mat_idx=mat)
    # Forked side twig
    a2 = a + 0.55
    p3 = (0.36 * math.cos(a2), 0.36 * math.sin(a2), 0.52)
    add_tube(bm, uv_layer, [p1, p3], [0.036, 0.018], segs=6, samples=4, mat_idx=mat)
    add_sphere(bm, uv_layer, p3, 0.020, segs=6, rings=4, mat_idx=mat)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="coral_cluster",
        materials=[
            {"name": "tp_corl_pink",   "rgba": [0.88, 0.38, 0.42, 1.0], "roughness": 0.78, "tint": [0.88, 0.38, 0.42]},
            {"name": "tp_corl_orange", "rgba": [0.90, 0.54, 0.24, 1.0], "roughness": 0.78, "tint": [0.90, 0.54, 0.24]},
            {"name": "tp_corl_rock",   "rgba": [0.42, 0.44, 0.42, 1.0], "roughness": 0.92, "tint": [0.42, 0.44, 0.42]},
        ],
        donor_map={"tp_corl_pink": "ceramic_cream", "tp_corl_orange": "ceramic_cream", "tp_corl_rock": "stone_dark"},
        size_units=80,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
