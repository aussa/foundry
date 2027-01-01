#!/usr/bin/env python3
"""Build Twilight Princess Gerudo ribbed saguaro cactus (fluted green trunk, twin curved arms & desert blossoms)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Ribbed saguaro main trunk (2.25m tall)
segs = 16
levels = [(0.00, 0.18), (0.40, 0.20), (1.20, 0.21), (1.95, 0.19), (2.15, 0.13), (2.24, 0.03)]
rings = []
for z, rb in levels:
    rings.append([
        bm.verts.new(((rb * (1.0 + 0.10 * math.cos(2 * math.pi * j / segs * 8.0))) * math.cos(2 * math.pi * j / segs),
                      (rb * (1.0 + 0.10 * math.cos(2 * math.pi * j / segs * 8.0))) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0, flip=False)

# Twin classic bent saguaro arms on ±X at staggered heights
add_tube(bm, uv_layer, [(-0.16, 0.0, 0.95), (-0.48, 0.0, 0.98), (-0.54, 0.0, 1.32), (-0.54, 0.0, 1.76)], [0.13, 0.13, 0.13, 0.11], segs=10, samples=10, mat_idx=0)
add_sphere(bm, uv_layer, (-0.54, 0.0, 1.77), 0.11, segs=10, rings=5, mat_idx=0)
add_tube(bm, uv_layer, [(0.16, 0.0, 1.28), (0.46, 0.0, 1.30), (0.50, 0.0, 1.62), (0.50, 0.0, 1.98)], [0.12, 0.12, 0.12, 0.10], segs=10, samples=10, mat_idx=0)
add_sphere(bm, uv_layer, (0.50, 0.0, 1.99), 0.10, segs=10, rings=5, mat_idx=0)

# Small yellow-pink desert cactus blossoms on the tips
for bx, bz in [(0.0, 2.26), (-0.54, 1.88), (0.50, 2.09)]:
    add_sphere(bm, uv_layer, (bx, 0.0, bz), 0.045, segs=7, rings=4, scale=(1.0, 1.0, 0.65), mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="cactus_saguaro",
        materials=[
            {"name": "tp_cact_green",  "rgba": [0.28, 0.50, 0.24, 1.0], "roughness": 0.82, "tint": [0.28, 0.50, 0.24]},
            {"name": "tp_cact_flower", "rgba": [0.92, 0.78, 0.24, 1.0], "roughness": 0.65, "tint": [0.92, 0.78, 0.24]},
        ],
        donor_map={"tp_cact_green": "foliage_green", "tp_cact_flower": "ceramic_cream"},
        size_units=235,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
