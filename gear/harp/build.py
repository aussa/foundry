#!/usr/bin/env python3
"""Build Twilight Princess ornate handheld Goddess/Sheikah harp (curved golden-trimmed frame & 9 taut strings)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Ornate handheld harp standing upright in XZ plane (0.48m tall)
add_tube(bm, uv_layer, [(-0.10, 0.0, 0.02), (-0.12, 0.0, 0.24), (-0.08, 0.0, 0.46)], [0.026, 0.022, 0.020], segs=8, samples=8, mat_idx=0)  # pillar
add_tube(bm, uv_layer, [(-0.08, 0.0, 0.46), (0.04, 0.0, 0.44), (0.16, 0.0, 0.36)], [0.020, 0.022, 0.020], segs=8, samples=8, mat_idx=1)  # S-curved neck
add_tube(bm, uv_layer, [(0.16, 0.0, 0.36), (0.06, 0.0, 0.16), (-0.10, 0.0, 0.02)], [0.022, 0.032, 0.030], segs=8, samples=8, mat_idx=0)  # soundbox
# 8 golden harp strings
for i in range(8):
    t = (i + 1) / 9.0
    x = -0.07 + t * 0.21
    z_top = 0.455 - t * 0.085
    z_bot = 0.04 + t * 0.28
    add_tube(bm, uv_layer, [(x, 0.0, z_bot), (x, 0.0, z_top)], 0.0028, segs=4, samples=2, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="harp",
        materials=[
            {"name": "tp_harp_wood", "rgba": [0.56, 0.34, 0.18, 1.0], "roughness": 0.55, "tint": [0.56, 0.34, 0.18]},
            {"name": "tp_harp_gold", "rgba": [0.88, 0.70, 0.24, 1.0], "roughness": 0.26, "metallic": 0.90, "tint": [0.88, 0.70, 0.24]},
        ],
        donor_map={"tp_harp_wood": "wood_dark", "tp_harp_gold": "gold_ornate"},
        size_units=50,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
