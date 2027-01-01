#!/usr/bin/env python3
"""Build Twilight Princess dungeon iron floor spike trap (riveted stone/iron frame plate with 16 sharp forged spikes)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Square dungeon floor spike trap: 1.20m x 1.20m stone-framed iron plate with 4x4 grid of tall forged spikes
# 1. Beveled stone perimeter frame & recessed iron plate
add_box(bm, uv_layer, (1.24, 1.24, 0.055), (0.0, 0.0, 0.0275), mat_idx=0, bevel=0.012)
add_box(bm, uv_layer, (1.06, 1.06, 0.040), (0.0, 0.0, 0.045), mat_idx=1, bevel=0.006)

# 2. 4x4 grid of 16 sharp forged-iron floor spikes with collared sockets
for ix in range(4):
    for iy in range(4):
        sx = -0.36 + ix * 0.24
        sy = -0.36 + iy * 0.24
        # Socket collar
        add_lathe(bm, uv_layer, [(0.055, 0.062), (0.050, 0.085), (0.036, 0.088)], segs=8, center=(sx, sy, 0.0), mat_idx=1)
        # Tall tapered iron spike
        add_lathe(bm, uv_layer, [(0.034, 0.082), (0.022, 0.28), (0.002, 0.44)], segs=8, center=(sx, sy, 0.0), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="spike_trap",
        materials=[
            {"name": "tp_spkt_stone", "rgba": [0.44, 0.43, 0.41, 1.0], "roughness": 0.90, "tint": [0.44, 0.43, 0.41]},
            {"name": "tp_spkt_iron",  "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.48, "metallic": 0.85, "tint": [0.24, 0.25, 0.28]},
            {"name": "tp_spkt_spike", "rgba": [0.56, 0.58, 0.62, 1.0], "roughness": 0.30, "metallic": 0.90, "tint": [0.56, 0.58, 0.62]},
        ],
        donor_map={
            "tp_spkt_stone": "stone_dark",
            "tp_spkt_iron":  "iron_forged",
            "tp_spkt_spike": "iron_forged",
        },
        size_units=125,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
