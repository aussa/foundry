#!/usr/bin/env python3
"""Build Twilight Princess unlit stone dungeon brazier (carved hollow octagonal stone basin with cold grey ash & charred wood)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Carved octagonal temple stone brazier (0.76m wide x 0.92m tall), genuinely hollow with cold grey ash mound
outer_prof = [
    (0.32, 0.00), (0.30, 0.12), (0.20, 0.20), (0.17, 0.56),
    (0.24, 0.64), (0.38, 0.78), (0.39, 0.88), (0.35, 0.92),
]
add_hollow_lathe(bm, uv_layer, outer_prof, wall_thickness=0.055, floor_z=0.72, segs=8, mat_idx=0)

# Bronze/iron decorative collar band around pedestal waist
add_lathe(bm, uv_layer, [(0.19, 0.52), (0.19, 0.58)], segs=8, mat_idx=1, cap_bot=False, cap_top=False)

# Cold grey ash mound + 3 charred unlit firewood sticks resting inside the hollow bowl
add_lathe(bm, uv_layer, [(0.29, 0.74), (0.20, 0.79), (0.08, 0.82), (0.002, 0.83)], segs=12, mat_idx=2, cap_bot=False, cap_top=True)
for ang in (0.4, 1.8, 3.0):
    ca, sa = math.cos(ang), math.sin(ang)
    add_tube(bm, uv_layer, [(-0.18 * ca, -0.18 * sa, 0.79), (0.18 * ca, 0.18 * sa, 0.84)], 0.024, segs=6, samples=2, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="brazier_unlit",
        materials=[
            {"name": "tp_braz_stone", "rgba": [0.46, 0.45, 0.43, 1.0], "roughness": 0.90, "tint": [0.46, 0.45, 0.43]},
            {"name": "tp_braz_iron",  "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.45, "metallic": 0.84, "tint": [0.26, 0.27, 0.30]},
            {"name": "tp_braz_ash",   "rgba": [0.58, 0.58, 0.56, 1.0], "roughness": 0.95, "tint": [0.58, 0.58, 0.56]},
            {"name": "tp_braz_char",  "rgba": [0.16, 0.15, 0.14, 1.0], "roughness": 0.95, "tint": [0.16, 0.15, 0.14]},
        ],
        donor_map={
            "tp_braz_stone": "stone_dark",
            "tp_braz_iron":  "iron_forged",
            "tp_braz_ash":   "stone_dark",
            "tp_braz_char":  "wood_dark",
        },
        size_units=95,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
