#!/usr/bin/env python3
"""Build Twilight Princess iron dungeon portcullis gate (heavy lattice iron bars, spiked bottom teeth & top hoist rings)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Heavy forged-iron dungeon portcullis gate: 2.00m wide (X) x 2.30m tall (Z)
# 1. Outer heavy iron frame (left/right stiles, top beam, lower crossbar)
for sx in (-0.96, 0.96):
    add_box(bm, uv_layer, (0.09, 0.09, 2.26), (sx, 0.0, 1.15), mat_idx=0, bevel=0.008)
add_box(bm, uv_layer, (2.02, 0.10, 0.11), (0.0, 0.0, 2.24), mat_idx=0, bevel=0.008)

# 2. Five horizontal iron lattice crossbars
for sz in (0.28, 0.76, 1.24, 1.72):
    add_box(bm, uv_layer, (1.92, 0.065, 0.065), (0.0, 0.0, sz), mat_idx=0, bevel=0.006)

# 3. Seven vertical iron bars with wicked pointed drop-spikes along the bottom (z = 0..0.28)
for i in range(7):
    sx = -0.72 + i * 0.24
    add_tube(bm, uv_layer, [(sx, 0.0, 0.24), (sx, 0.0, 2.24)], 0.026, segs=8, samples=2, mat_idx=0)
    # Tapered bottom spike tooth
    add_tube(bm, uv_layer, [(sx, 0.0, 0.26), (sx, 0.0, 0.00)], [0.028, 0.004], segs=6, samples=2, mat_idx=1)

# 4. Twin forged-iron hoist rings on top beam
for sx in (-0.60, 0.60):
    pts = [(sx + 0.075 * math.cos(2 * math.pi * j / 12), 0.0, 2.34 + 0.075 * math.sin(2 * math.pi * j / 12)) for j in range(13)]
    add_tube(bm, uv_layer, pts, 0.015, segs=6, samples=12, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="portcullis",
        materials=[
            {"name": "tp_port_iron",  "rgba": [0.22, 0.23, 0.26, 1.0], "roughness": 0.48, "metallic": 0.85, "tint": [0.22, 0.23, 0.26]},
            {"name": "tp_port_steel", "rgba": [0.38, 0.40, 0.44, 1.0], "roughness": 0.36, "metallic": 0.88, "tint": [0.38, 0.40, 0.44]},
        ],
        donor_map={
            "tp_port_iron":  "iron_forged",
            "tp_port_steel": "iron_forged",
        },
        size_units=240,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
