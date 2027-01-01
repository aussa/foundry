#!/usr/bin/env python3
"""Build Twilight Princess leather arrow quiver (hollow cylindrical leather quiver with brass bands & 7 feathered arrows)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Hollow cylindrical leather quiver standing upright (0.56m tall)
add_hollow_lathe(bm, uv_layer, [(0.068, 0.00), (0.076, 0.24), (0.088, 0.52)], wall_thickness=0.010, floor_z=0.04, segs=14, mat_idx=0)
for hz, hr in [(0.08, 0.074), (0.46, 0.088)]:
    add_lathe(bm, uv_layer, [(hr, hz - 0.015), (hr, hz + 0.015)], segs=14, mat_idx=1, cap_bot=False, cap_top=False)

# 7 feathered arrows tucked inside the quiver
for i in range(7):
    a = (i / 6.0) * 2.0 * math.pi if i < 6 else 0.0
    r = 0.036 if i < 6 else 0.0
    ax, ay = r * math.cos(a), r * math.sin(a)
    add_tube(bm, uv_layer, [(ax * 0.5, ay * 0.5, 0.30), (ax * 1.4, ay * 1.4, 0.72 + (i % 2) * 0.03)], 0.006, segs=5, samples=2, mat_idx=2)
    # Feather fletching near top
    add_tube(bm, uv_layer, [(ax * 1.3, ay * 1.3, 0.62), (ax * 1.4, ay * 1.4, 0.71)], [(0.004, 0.022), (0.003, 0.016)], segs=4, samples=2, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="quiver",
        materials=[
            {"name": "tp_quiv_leather", "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.68, "tint": [0.44, 0.26, 0.14]},
            {"name": "tp_quiv_brass",   "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.32, "metallic": 0.86, "tint": [0.84, 0.66, 0.26]},
            {"name": "tp_quiv_shaft",   "rgba": [0.68, 0.52, 0.30, 1.0], "roughness": 0.78, "tint": [0.68, 0.52, 0.30]},
            {"name": "tp_quiv_fletch",  "rgba": [0.86, 0.82, 0.72, 1.0], "roughness": 0.85, "tint": [0.86, 0.82, 0.72]},
        ],
        donor_map={"tp_quiv_leather": "wood_dark", "tp_quiv_brass": "gold_ornate", "tp_quiv_shaft": "wood_plank", "tp_quiv_fletch": "ceramic_cream"},
        size_units=78,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
