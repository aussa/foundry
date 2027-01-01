#!/usr/bin/env python3
"""Build Twilight Princess Snowpeak sculpted snowbank drift mound."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

segs = 18
levels = [(0.00, 0.86, 0.56), (0.08, 0.78, 0.50), (0.20, 0.58, 0.36), (0.30, 0.28, 0.18), (0.34, 0.04, 0.03)]
rings = []
for il, (z, rx, ry) in enumerate(levels):
    rings.append([
        bm.verts.new((rx * (1.0 + 0.08 * math.sin(2 * math.pi * j / segs * 2.0 + il)) * math.cos(2 * math.pi * j / segs),
                      ry * (1.0 + 0.08 * math.cos(2 * math.pi * j / segs * 3.0)) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0, flip=False)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="snow_drift",
        materials=[
            {"name": "tp_snow_white", "rgba": [0.90, 0.94, 0.98, 1.0], "roughness": 0.62, "tint": [0.90, 0.94, 0.98]},
        ],
        donor_map={"tp_snow_white": "ceramic_cream"},
        size_units=175,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
