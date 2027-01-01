#!/usr/bin/env python3
"""Build Twilight Princess angular cliffside rock slab (layered faceted granite outcrop with striated cliff ledges)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Tall angular faceted cliff rock slab (1.8m wide x 2.2m tall)
segs = 9
levels = [(0.00, 0.92, 0.65), (0.45, 0.86, 0.60), (1.10, 0.72, 0.52), (1.75, 0.54, 0.38), (2.18, 0.24, 0.18)]
rings = []
for il, (z, rx, ry) in enumerate(levels):
    rings.append([
        bm.verts.new((rx * (1.0 + 0.14 * math.sin(2 * math.pi * j / segs * 3.0 + il * 1.4)) * math.cos(2 * math.pi * j / segs),
                      ry * (1.0 + 0.14 * math.cos(2 * math.pi * j / segs * 2.0 - il)) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=2.5)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0, flip=False)

# Secondary buttress boulder fused to the side
add_box(bm, uv_layer, (0.75, 0.62, 0.95), (0.68, -0.18, 0.46), rot_z=0.35, mat_idx=1, bevel=0.14)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="cliff_rock",
        materials=[
            {"name": "tp_clif_rock", "rgba": [0.46, 0.44, 0.41, 1.0], "roughness": 0.92, "tint": [0.46, 0.44, 0.41]},
            {"name": "tp_clif_dark", "rgba": [0.36, 0.35, 0.33, 1.0], "roughness": 0.94, "tint": [0.36, 0.35, 0.33]},
        ],
        donor_map={"tp_clif_rock": "stone_dark", "tp_clif_dark": "stone_dark"},
        size_units=225,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
