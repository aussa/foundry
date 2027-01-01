#!/usr/bin/env python3
"""Build Twilight Princess leather-head hand drum (wooden shell, taut parchment drumhead, zigzag tension cords & drumsticks)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Hand drum standing upright (0.36m diameter x 0.28m tall)
add_lathe(bm, uv_layer, [(0.16, 0.00), (0.18, 0.14), (0.165, 0.26)], segs=18, mat_idx=0)
# Taut cream parchment drumhead
add_lathe(bm, uv_layer, [(0.172, 0.24), (0.172, 0.275), (0.002, 0.278)], segs=18, mat_idx=1)
# Zigzag leather tension lacing around the drum shell
for i in range(10):
    a0 = (i / 10.0) * 2.0 * math.pi
    a1 = ((i + 0.5) / 10.0) * 2.0 * math.pi
    a2 = ((i + 1.0) / 10.0) * 2.0 * math.pi
    add_tube(bm, uv_layer, [
        (0.175 * math.cos(a0), 0.175 * math.sin(a0), 0.25),
        (0.172 * math.cos(a1), 0.172 * math.sin(a1), 0.03),
        (0.175 * math.cos(a2), 0.175 * math.sin(a2), 0.25),
    ], 0.007, segs=5, samples=4, mat_idx=2)

# Pair of wooden drumsticks resting across the drumhead
for dy, rot in [(-0.03, 0.18), (0.04, -0.22)]:
    ca, sa = math.cos(rot), math.sin(rot)
    add_tube(bm, uv_layer, [(-0.18 * ca, dy - 0.18 * sa, 0.288), (0.16 * ca, dy + 0.16 * sa, 0.288)], [0.008, 0.005], segs=6, samples=2, mat_idx=0)
    add_sphere(bm, uv_layer, (0.165 * ca, dy + 0.165 * sa, 0.288), 0.014, segs=7, rings=4, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="drum",
        materials=[
            {"name": "tp_drum_wood", "rgba": [0.48, 0.30, 0.16, 1.0], "roughness": 0.78, "tint": [0.48, 0.30, 0.16]},
            {"name": "tp_drum_head", "rgba": [0.88, 0.80, 0.62, 1.0], "roughness": 0.75, "tint": [0.88, 0.80, 0.62]},
            {"name": "tp_drum_cord", "rgba": [0.34, 0.22, 0.12, 1.0], "roughness": 0.82, "tint": [0.34, 0.22, 0.12]},
        ],
        donor_map={"tp_drum_wood": "wood_dark", "tp_drum_head": "ceramic_cream", "tp_drum_cord": "wood_dark"},
        size_units=42,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
