#!/usr/bin/env python3
"""Build Twilight Princess flanged iron mace (leather-wrapped shaft, 6-flange iron head & spiked finial)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

add_tube(bm, uv_layer, [(0.0, -0.34, 0.08), (0.0, 0.26, 0.08)], [0.020, 0.022], segs=8, samples=4, mat_idx=0)
add_sphere(bm, uv_layer, (0.0, -0.36, 0.08), 0.028, segs=8, rings=5, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, 0.26, 0.08), (0.0, 0.36, 0.08)], [0.018, 0.003], segs=6, samples=2, mat_idx=1)
for i in range(6):
    a = (i / 6.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.0, 0.16, 0.08), (0.075 * ca, 0.16, 0.08 + 0.075 * sa)], [(0.008, 0.075), (0.003, 0.045)], segs=5, samples=3, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="mace",
        materials=[
            {"name": "tp_mace_grip", "rgba": [0.38, 0.24, 0.14, 1.0], "roughness": 0.74, "tint": [0.38, 0.24, 0.14]},
            {"name": "tp_mace_iron", "rgba": [0.34, 0.36, 0.40, 1.0], "roughness": 0.38, "metallic": 0.88, "tint": [0.34, 0.36, 0.40]},
        ],
        donor_map={"tp_mace_grip": "wood_dark", "tp_mace_iron": "iron_forged"},
        size_units=75,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
