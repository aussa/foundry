#!/usr/bin/env python3
"""Build Twilight Princess detailed leather adventurer's backpack (spiral-rolled bedroll, pouches, brass buckles & tin mug)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Detailed leather adventurer's backpack (0.46w x 0.28d x 0.56h)
# 1. Plump main leather pack body with reinforced leather bottom boot
add_box(bm, uv_layer, (0.35, 0.21, 0.44), (0.0, 0.0, 0.225), mat_idx=0, bevel=0.045)
add_box(bm, uv_layer, (0.36, 0.22, 0.08), (0.0, 0.0, 0.042), mat_idx=1, bevel=0.018)

# 2. Overlapping contoured top flap draped down the front (-Y) + front center pocket
add_box(bm, uv_layer, (0.37, 0.24, 0.10), (0.0, -0.01, 0.42), mat_idx=1, bevel=0.025)
add_box(bm, uv_layer, (0.35, 0.04, 0.19), (0.0, -0.118, 0.345), mat_idx=1, bevel=0.012)
# Front belly pocket with buckle
add_box(bm, uv_layer, (0.18, 0.055, 0.13), (0.0, -0.125, 0.155), mat_idx=0, bevel=0.014)
add_box(bm, uv_layer, (0.185, 0.06, 0.036), (0.0, -0.126, 0.215), mat_idx=1, bevel=0.008)
add_box(bm, uv_layer, (0.028, 0.015, 0.028), (0.0, -0.155, 0.195), mat_idx=2, bevel=0.003)

# Twin vertical leather straps + brass buckles + brass rivets on front (-Y)
for sx in (-0.11, 0.11):
    add_box(bm, uv_layer, (0.032, 0.018, 0.32), (sx, -0.128, 0.25), mat_idx=1, bevel=0.004)
    add_box(bm, uv_layer, (0.044, 0.026, 0.036), (sx, -0.132, 0.24), mat_idx=2, bevel=0.004)
    add_sphere(bm, uv_layer, (sx, -0.138, 0.38), 0.008, segs=6, rings=3, mat_idx=2)

# 3. Twin rounded side pouches on ±X + hanging metal camp mug clipped to +X pouch
for sx in (-0.20, 0.20):
    add_box(bm, uv_layer, (0.088, 0.14, 0.18), (sx, 0.0, 0.17), mat_idx=0, bevel=0.020)
    add_box(bm, uv_layer, (0.094, 0.145, 0.045), (sx, 0.0, 0.255), mat_idx=1, bevel=0.010)
    add_box(bm, uv_layer, (0.015, 0.026, 0.026), (sx + (0.048 if sx > 0 else -0.048), 0.0, 0.235), mat_idx=2, bevel=0.003)

# Side pouches cleanly fastened to ±X without floating cup

# 4. Spiral-rolled bedroll strapped across the top with visible concentric roll ends & twin leather cinch straps!
add_tube(bm, uv_layer, [(-0.23, 0.01, 0.505), (0.23, 0.01, 0.505)], 0.062, segs=14, samples=4, mat_idx=3)
for sx in (-0.232, 0.232):
    for r_ring, m_idx in [(0.046, 1), (0.030, 3), (0.016, 1)]:
        pts = [(sx, 0.01 + r_ring * math.cos(2 * math.pi * j / 12), 0.505 + r_ring * math.sin(2 * math.pi * j / 12)) for j in range(13)]
        add_tube(bm, uv_layer, pts, 0.007, segs=5, samples=12, mat_idx=m_idx)
# Twin leather cinch straps & brass buckles holding the bedroll to the pack
for sx in (-0.11, 0.11):
    pts = [(sx, 0.01 + 0.068 * math.cos(2 * math.pi * j / 14), 0.505 + 0.068 * math.sin(2 * math.pi * j / 14)) for j in range(15)]
    add_tube(bm, uv_layer, pts, (0.006, 0.014), segs=5, samples=14, mat_idx=1)
    add_box(bm, uv_layer, (0.034, 0.030, 0.014), (sx, 0.01, 0.574), mat_idx=2, bevel=0.003)

# 5. Twin contoured padded leather shoulder straps + top carry loop on the back (+Y)
for sx in (-0.10, 0.10):
    add_tube(bm, uv_layer, [(sx, 0.095, 0.41), (sx * 1.15, 0.18, 0.26), (sx, 0.095, 0.07)], (0.010, 0.026), segs=6, samples=8, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="backpack",
        materials=[
            {"name": "tp_pack_leather", "rgba": [0.46, 0.28, 0.15, 1.0], "roughness": 0.68, "tint": [0.46, 0.28, 0.15]},
            {"name": "tp_pack_dark",    "rgba": [0.30, 0.18, 0.10, 1.0], "roughness": 0.62, "tint": [0.30, 0.18, 0.10]},
            {"name": "tp_pack_brass",   "rgba": [0.86, 0.68, 0.26, 1.0], "roughness": 0.30, "metallic": 0.86, "tint": [0.86, 0.68, 0.26]},
            {"name": "tp_pack_roll",    "rgba": [0.76, 0.68, 0.52, 1.0], "roughness": 0.88, "tint": [0.76, 0.68, 0.52]},
            {"name": "tp_pack_tin",     "rgba": [0.64, 0.66, 0.70, 1.0], "roughness": 0.35, "metallic": 0.88, "tint": [0.64, 0.66, 0.70]},
        ],
        donor_map={
            "tp_pack_leather": "wood_dark",
            "tp_pack_dark":    "wood_dark",
            "tp_pack_brass":   "gold_ornate",
            "tp_pack_roll":    "ceramic_cream",
            "tp_pack_tin":     "iron_forged",
        },
        size_units=60,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
