#!/usr/bin/env python3
"""Build Twilight Princess coastal/desert palm tree (curved ringed trunk, coconut cluster & arching palm fronds)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Curved palm trunk (3.4m tall) with ringed segments
trunk_pts = [(0.0, 0.0, 0.0), (0.14, 0.06, 0.85), (0.34, 0.14, 1.80), (0.48, 0.18, 2.70), (0.54, 0.20, 3.35)]
add_tube(bm, uv_layer, trunk_pts, [0.22, 0.18, 0.15, 0.125, 0.105], segs=10, samples=14, mat_idx=0)
# 3 coconuts nestled under the crown
for i in range(3):
    a = i * 2.0 * math.pi / 3.0
    add_sphere(bm, uv_layer, (0.54 + 0.12 * math.cos(a), 0.20 + 0.12 * math.sin(a), 3.24), 0.085, segs=8, rings=5, mat_idx=2)
# 9 sweeping arched palm fronds radiating from the crown
for i in range(9):
    a = (i / 9.0) * 2.0 * math.pi + (i % 2) * 0.15
    ca, sa = math.cos(a), math.sin(a)
    drop = 0.35 if i % 2 == 0 else 0.10
    pts = [
        (0.54, 0.20, 3.36),
        (0.54 + 0.45 * ca, 0.20 + 0.45 * sa, 3.68 - drop * 0.3),
        (0.54 + 0.95 * ca, 0.20 + 0.95 * sa, 3.62 - drop),
        (0.54 + 1.42 * ca, 0.20 + 1.42 * sa, 3.22 - drop * 1.4),
        (0.54 + 1.72 * ca, 0.20 + 1.72 * sa, 2.76 - drop * 1.6),
    ]
    add_tube(bm, uv_layer, pts, [(0.02, 0.08), (0.03, 0.18), (0.03, 0.22), (0.02, 0.14), (0.005, 0.02)], segs=5, samples=8, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="tree_palm",
        materials=[
            {"name": "tp_palm_trunk", "rgba": [0.48, 0.35, 0.22, 1.0], "roughness": 0.90, "tint": [0.48, 0.35, 0.22]},
            {"name": "tp_palm_frond", "rgba": [0.30, 0.56, 0.22, 1.0], "roughness": 0.80, "tint": [0.30, 0.56, 0.22]},
            {"name": "tp_palm_nut",   "rgba": [0.34, 0.22, 0.12, 1.0], "roughness": 0.85, "tint": [0.34, 0.22, 0.12]},
        ],
        donor_map={"tp_palm_trunk": "wood_dark", "tp_palm_frond": "foliage_green", "tp_palm_nut": "wood_dark"},
        size_units=360,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
