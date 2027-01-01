from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Batched shelf row of 10 detailed hardcover books with 12 subtle darker-parchment page lines per book
import random
rng = random.Random(101)

x = -0.220
for i in range(10):
    w = rng.uniform(0.032, 0.048)
    d = rng.uniform(0.165, 0.205)
    h = rng.uniform(0.215, 0.275)
    mat_cover = i % 3
    cx = x + w * 0.5
    # Recessed cream page block
    add_box(bm, uv_layer, (w - 0.010, d - 0.014, h - 0.014), (cx, 0.004, h * 0.5), mat_idx=3, uv_scale=3.0)
    # 12 fine page-edge lines slightly darker than the cream pages
    span = w - 0.013
    for pi in range(12):
        px = cx - span * 0.5 + span * pi / 11.0
        add_box(bm, uv_layer, (0.0005, d - 0.012, h - 0.012), (px, 0.0045, h * 0.5), mat_idx=5, uv_scale=4.0)
    # Left & right overhanging cover boards + spine on -Y
    add_box(bm, uv_layer, (0.005, d, h), (cx - w * 0.5 + 0.0025, 0.0, h * 0.5), mat_idx=mat_cover, uv_scale=2.5)
    add_box(bm, uv_layer, (0.005, d, h), (cx + w * 0.5 - 0.0025, 0.0, h * 0.5), mat_idx=mat_cover, uv_scale=2.5)
    add_box(bm, uv_layer, (w, 0.010, h), (cx, -d * 0.5 + 0.005, h * 0.5), mat_idx=mat_cover, bevel=0.002, uv_scale=2.5)
    # 2 raised gold spine bands per book
    for frac in (0.22, 0.78):
        add_box(bm, uv_layer, (w + 0.002, 0.013, 0.007), (cx, -d * 0.5 + 0.004, h * frac), mat_idx=4, uv_scale=4.0)
    x += w + 0.002
'''


def build():
    build_asset(
        out_dir=HERE,
        name="book_row",
        materials=[
            {"name": "tp_brow_red",      "rgba": [0.58, 0.16, 0.14, 1.0], "roughness": 0.78, "tint": [0.66, 0.18, 0.16]},
            {"name": "tp_brow_blue",     "rgba": [0.20, 0.30, 0.48, 1.0], "roughness": 0.78, "tint": [0.24, 0.36, 0.58]},
            {"name": "tp_brow_brown",    "rgba": [0.44, 0.28, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_brow_pages",    "rgba": [0.92, 0.88, 0.78, 1.0], "roughness": 0.88},
            {"name": "tp_brow_gold",     "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.30, "metallic": 0.85},
            {"name": "tp_brow_pageline", "rgba": [0.74, 0.69, 0.58, 1.0], "roughness": 0.90, "tint": [0.74, 0.70, 0.60]},
        ],
        donor_map={
            "tp_brow_red":      "ceramic_cream",
            "tp_brow_blue":     "ceramic_cream",
            "tp_brow_brown":    "wood_dark",
            "tp_brow_pages":    "ceramic_cream",
            "tp_brow_gold":     "gold_ornate",
            "tp_brow_pageline": "ceramic_cream",
        },
        size_units=45,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
