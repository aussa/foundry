#!/usr/bin/env python3
"""Build Twilight Princess furled canvas sail on wooden spar (tapered yardarm, bundled sail folds & rope lashings)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Furled sail lashed to a 2.2m wooden spar resting horizontally on the dock
# 1. Tapered wooden yardarm spar along X (-1.10 to +1.10)
add_tube(bm, uv_layer, [(-1.10, 0.0, 0.12), (0.0, 0.0, 0.12), (1.10, 0.0, 0.12)], [0.036, 0.056, 0.036], segs=10, samples=6, mat_idx=0)
# End iron rings
for sx in (-1.04, 1.04):
    add_tube(bm, uv_layer, [(sx - 0.02, 0.0, 0.12), (sx + 0.02, 0.0, 0.12)], 0.042, segs=10, samples=2, mat_idx=3)

# 2. Plump bundled canvas sail furled along the underside/front of the spar (pinched at 5 rope lashings)
sail_pts = []
sail_radii = []
n_pts = 24
for i in range(n_pts + 1):
    t = i / n_pts
    x = -0.90 + 1.80 * t
    # Pinch at 5 evenly spaced lashing positions
    pinch = abs(math.sin(t * 5.0 * math.pi))
    end_taper = math.sin(t * math.pi) ** 0.35
    r = (0.068 + 0.036 * pinch) * end_taper
    sail_pts.append((x, -0.02, 0.105))
    sail_radii.append((r * 0.92, r * 1.12))
add_tube(bm, uv_layer, sail_pts, sail_radii, segs=12, samples=24, mat_idx=1)

# 3. Five hemp rope lashings binding the furled sail to the spar
for k in range(5):
    x = -0.72 + k * 0.36
    pts = [(x, -0.02 + 0.095 * math.cos(2 * math.pi * j / 12), 0.11 + 0.095 * math.sin(2 * math.pi * j / 12)) for j in range(13)]
    add_tube(bm, uv_layer, pts, 0.011, segs=6, samples=12, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="sail_rolled",
        materials=[
            {"name": "tp_sail_spar",   "rgba": [0.46, 0.32, 0.19, 1.0], "roughness": 0.84, "tint": [0.46, 0.32, 0.19]},
            {"name": "tp_sail_canvas", "rgba": [0.84, 0.78, 0.66, 1.0], "roughness": 0.88, "tint": [0.84, 0.78, 0.66]},
            {"name": "tp_sail_rope",   "rgba": [0.64, 0.50, 0.30, 1.0], "roughness": 0.88, "tint": [0.64, 0.50, 0.30]},
            {"name": "tp_sail_iron",   "rgba": [0.28, 0.29, 0.32, 1.0], "roughness": 0.45, "metallic": 0.84, "tint": [0.28, 0.29, 0.32]},
        ],
        donor_map={
            "tp_sail_spar":   "wood_dark",
            "tp_sail_canvas": "ceramic_cream",
            "tp_sail_rope":   "wood_plank",
            "tp_sail_iron":   "iron_forged",
        },
        size_units=225,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
