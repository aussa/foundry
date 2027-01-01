#!/usr/bin/env python3
"""Build Twilight Princess clay Ocarina of Time-style ocarina (deep cobalt blue ceramic chamber, silver band & finger holes)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Iconic cobalt-blue ceramic ocarina (0.20m long)
add_sphere(bm, uv_layer, (0.0, 0.0, 0.042), 0.068, segs=16, rings=10, scale=(1.35, 0.85, 0.62), mat_idx=0)
# Tapered mouthpiece stem
add_tube(bm, uv_layer, [(0.02, -0.04, 0.042), (0.04, -0.105, 0.038)], [(0.024, 0.022), (0.014, 0.016)], segs=10, samples=4, mat_idx=0)
# Silver Triforce band around mouthpiece
add_tube(bm, uv_layer, [(0.025, -0.065, 0.041), (0.032, -0.082, 0.040)], 0.022, segs=10, samples=2, mat_idx=1)
# 6 dark finger holes along the top surface
for hx, hy in [(-0.045, 0.015), (-0.020, 0.022), (0.005, 0.020), (0.032, 0.012), (-0.030, -0.012), (0.005, -0.014)]:
    add_sphere(bm, uv_layer, (hx, hy, 0.078), 0.008, segs=6, rings=3, scale=(1.0, 1.0, 0.35), mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="flute_ocarina",
        materials=[
            {"name": "tp_ocar_blue",   "rgba": [0.16, 0.30, 0.72, 1.0], "roughness": 0.28, "tint": [0.16, 0.30, 0.72]},
            {"name": "tp_ocar_silver", "rgba": [0.78, 0.80, 0.84, 1.0], "roughness": 0.24, "metallic": 0.90, "tint": [0.78, 0.80, 0.84]},
            {"name": "tp_ocar_hole",   "rgba": [0.08, 0.09, 0.12, 1.0], "roughness": 0.90, "tint": [0.08, 0.09, 0.12]},
        ],
        donor_map={"tp_ocar_blue": "ceramic_cream", "tp_ocar_silver": "iron_forged", "tp_ocar_hole": "iron_forged"},
        size_units=22,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
