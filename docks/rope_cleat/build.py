#!/usr/bin/env python3
"""Build Twilight Princess cast-iron dock rope cleat (bolted baseplate, twin stanchions & flared horns)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Heavy cast-iron horn cleat: 0.36m long (X) x 0.11m wide (Y) x 0.11m tall (Z)
# 1. Beveled oval/rectangular iron baseplate bolted to the dock
add_box(bm, uv_layer, (0.20, 0.095, 0.022), (0.0, 0.0, 0.011), mat_idx=0, bevel=0.006)
# 4 forged bolt heads
for sx in (-0.072, 0.072):
    for sy in (-0.028, 0.028):
        add_sphere(bm, uv_layer, (sx, sy, 0.025), 0.011, segs=6, rings=3, scale=(1.0, 1.0, 0.6), mat_idx=1)

# 2. Twin angled stanchion legs rising from baseplate to the horn bar
for sx in (-0.048, 0.048):
    add_tube(bm, uv_layer, [(sx, 0.0, 0.018), (sx * 1.15, 0.0, 0.078)], [0.020, 0.018], segs=8, samples=3, mat_idx=0)

# 3. Swept double-ended horn bar across the top
horn_pts = [
    (-0.185, 0.0, 0.098),
    (-0.110, 0.0, 0.086),
    ( 0.000, 0.0, 0.084),
    ( 0.110, 0.0, 0.086),
    ( 0.185, 0.0, 0.098),
]
add_tube(bm, uv_layer, horn_pts, [(0.010, 0.012), (0.018, 0.022), (0.022, 0.026), (0.018, 0.022), (0.010, 0.012)], segs=10, samples=14, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="rope_cleat",
        materials=[
            {"name": "tp_cleat_iron", "rgba": [0.28, 0.29, 0.32, 1.0], "roughness": 0.46, "metallic": 0.86, "tint": [0.28, 0.29, 0.32]},
            {"name": "tp_cleat_bolt", "rgba": [0.42, 0.44, 0.48, 1.0], "roughness": 0.38, "metallic": 0.90, "tint": [0.42, 0.44, 0.48]},
        ],
        donor_map={
            "tp_cleat_iron": "iron_forged",
            "tp_cleat_bolt": "iron_forged",
        },
        size_units=38,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
