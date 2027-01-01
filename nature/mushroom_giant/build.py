#!/usr/bin/env python3
"""Build Twilight Princess oversized giant cave/forest mushroom (curved stalk, ribbed gills, spotted red cap & mini shrooms)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Thick curved cream mushroom stalk (1.45m tall)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.0), (0.06, -0.04, 0.55), (-0.02, 0.02, 1.15)], [0.24, 0.16, 0.14], segs=14, samples=8, mat_idx=0)
# Oversized domed red-orange spotted cap (1.30m wide) with cream underside gills
cap_prof = [(0.14, 1.08), (0.62, 1.12), (0.65, 1.18), (0.56, 1.34), (0.36, 1.48), (0.14, 1.54), (0.002, 1.56)]
add_lathe(bm, uv_layer, cap_prof, segs=18, center=(-0.02, 0.02, 0.0), mat_fn=lambda i: 0 if i == 0 else 1)

# Cream spots scattered across the cap dome
for i in range(9):
    a = (i / 9.0) * 2.0 * math.pi + 0.2
    r = 0.36 if i % 2 == 0 else 0.20
    z = 1.42 if i % 2 == 0 else 1.50
    add_sphere(bm, uv_layer, (-0.02 + r * math.cos(a), 0.02 + r * math.sin(a), z), 0.065, segs=8, rings=4, scale=(1.0, 1.0, 0.45), mat_idx=0)

# Two smaller companion mushrooms at the base
for sx, sy, sc in [(-0.34, -0.22, 0.35), (0.30, 0.18, 0.28)]:
    add_tube(bm, uv_layer, [(sx, sy, 0.0), (sx, sy, 0.9 * sc)], [0.16 * sc, 0.10 * sc], segs=8, samples=3, mat_idx=0)
    add_lathe(bm, uv_layer, [(0.10 * sc, 0.85 * sc), (0.52 * sc, 0.92 * sc), (0.30 * sc, 1.25 * sc), (0.002, 1.34 * sc)], segs=12, center=(sx, sy, 0.0), mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="mushroom_giant",
        materials=[
            {"name": "tp_gmsh_stem", "rgba": [0.88, 0.82, 0.68, 1.0], "roughness": 0.80, "tint": [0.88, 0.82, 0.68]},
            {"name": "tp_gmsh_cap",  "rgba": [0.76, 0.24, 0.18, 1.0], "roughness": 0.68, "tint": [0.76, 0.24, 0.18]},
        ],
        donor_map={"tp_gmsh_stem": "ceramic_cream", "tp_gmsh_cap": "ceramic_cream"},
        size_units=160,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
