#!/usr/bin/env python3
"""Build Twilight Princess dungeon spiked hazard wall (iron-banded heavy timber wall with protruding forged spikes)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Spiked timber & iron dungeon hazard wall: 1.60m wide (X) x 1.60m tall (Z) x 0.24m thick (Y)
# 1. Heavy vertical timber wall planks + top/bottom/side iron frame bands
add_box(bm, uv_layer, (1.56, 0.22, 1.56), (0.0, 0.0, 0.80), mat_idx=0, bevel=0.012)
for sz in (0.14, 0.80, 1.46):
    add_box(bm, uv_layer, (1.62, 0.25, 0.09), (0.0, 0.0, sz), mat_idx=1, bevel=0.006)
for sx in (-0.76, 0.76):
    add_box(bm, uv_layer, (0.09, 0.25, 1.60), (sx, 0.0, 0.80), mat_idx=1, bevel=0.006)

# 2. 4x3 grid of 12 wicked forged-iron spikes jutting forward (-Y) from the wall
for ix in range(4):
    for iz in range(3):
        sx = -0.51 + ix * 0.34
        sz = 0.34 + iz * 0.46
        # Collar flange on front face
        add_tube(bm, uv_layer, [(sx, -0.11, sz), (sx, -0.15, sz)], 0.052, segs=8, samples=2, mat_idx=1)
        # Tapered protruding spike
        add_tube(bm, uv_layer, [(sx, -0.14, sz), (sx, -0.34, sz), (sx, -0.48, sz)], [0.036, 0.020, 0.003], segs=8, samples=3, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="spike_wall",
        materials=[
            {"name": "tp_spkw_wood",  "rgba": [0.38, 0.26, 0.16, 1.0], "roughness": 0.88, "tint": [0.38, 0.26, 0.16]},
            {"name": "tp_spkw_iron",  "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.46, "metallic": 0.85, "tint": [0.24, 0.25, 0.28]},
            {"name": "tp_spkw_spike", "rgba": [0.58, 0.60, 0.64, 1.0], "roughness": 0.28, "metallic": 0.92, "tint": [0.58, 0.60, 0.64]},
        ],
        donor_map={
            "tp_spkw_wood":  "wood_dark",
            "tp_spkw_iron":  "iron_forged",
            "tp_spkw_spike": "iron_forged",
        },
        size_units=165,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
