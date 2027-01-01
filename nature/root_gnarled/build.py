#!/usr/bin/env python3
"""Build Twilight Princess protruding gnarled tree root (twisting arching forest root with secondary root tendrils)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Main arching gnarled root emerging from ground, looping up to z = 0.54m, and diving back in
main_pts = [(-0.78, -0.10, 0.0), (-0.42, -0.04, 0.36), (0.0, 0.06, 0.52), (0.44, -0.02, 0.28), (0.82, 0.08, 0.0)]
add_tube(bm, uv_layer, main_pts, [0.15, 0.125, 0.105, 0.085, 0.055], segs=9, samples=14, mat_idx=0)
# Secondary branching root tendrils
add_tube(bm, uv_layer, [(-0.30, 0.0, 0.38), (-0.18, -0.32, 0.18), (-0.08, -0.54, 0.0)], [0.075, 0.050, 0.020], segs=7, samples=8, mat_idx=0)
add_tube(bm, uv_layer, [(0.22, 0.02, 0.42), (0.36, 0.32, 0.16), (0.48, 0.52, 0.0)], [0.068, 0.042, 0.018], segs=7, samples=8, mat_idx=0)
# Moss patches along the upper arch
add_sphere(bm, uv_layer, (-0.12, 0.02, 0.54), 0.10, segs=7, rings=4, scale=(1.4, 0.8, 0.4), mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="root_gnarled",
        materials=[
            {"name": "tp_root_bark", "rgba": [0.36, 0.26, 0.16, 1.0], "roughness": 0.90, "tint": [0.36, 0.26, 0.16]},
            {"name": "tp_root_moss", "rgba": [0.30, 0.46, 0.20, 1.0], "roughness": 0.92, "tint": [0.30, 0.46, 0.20]},
        ],
        donor_map={"tp_root_bark": "wood_dark", "tp_root_moss": "foliage_green"},
        size_units=165,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
