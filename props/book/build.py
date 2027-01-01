from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed standalone hardcover leather-bound book standing upright:
# overhanging leather boards, 4 raised gold spine ribs, recessed cream page block, and 24 subtle darker-parchment page lines.
W, D, H = 0.044, 0.185, 0.245
# Recessed cream page block
add_box(bm, uv_layer, (W - 0.012, D - 0.014, H - 0.014), (0.0, 0.004, H * 0.5), mat_idx=1, uv_scale=3.0)
# 24 fine page-edge lines slightly darker than the cream pages
for i in range(24):
    px = -0.015 + 0.030 * i / 23.0
    add_box(bm, uv_layer, (0.0005, D - 0.012, H - 0.012), (px, 0.0045, H * 0.5), mat_idx=3, uv_scale=4.0)

# Front and back overhanging leather cover boards + spine on -Y
add_box(bm, uv_layer, (0.006, D, H), (-W * 0.5 + 0.003, 0.0, H * 0.5), mat_idx=0, bevel=0.001, uv_scale=2.5)
add_box(bm, uv_layer, (0.006, D, H), ( W * 0.5 - 0.003, 0.0, H * 0.5), mat_idx=0, bevel=0.001, uv_scale=2.5)
add_box(bm, uv_layer, (W, 0.010, H), (0.0, -D * 0.5 + 0.005, H * 0.5), mat_idx=0, bevel=0.003, uv_scale=2.5)
# 4 raised gold spine ribs
for rz in (0.042, 0.098, 0.154, 0.208):
    add_box(bm, uv_layer, (W + 0.003, 0.014, 0.008), (0.0, -D * 0.5 + 0.004, rz), mat_idx=2, bevel=0.0015, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="book",
        materials=[
            {"name": "tp_book_cover",    "rgba": [0.54, 0.16, 0.14, 1.0], "roughness": 0.78, "tint": [0.62, 0.18, 0.16]},
            {"name": "tp_book_pages",    "rgba": [0.92, 0.88, 0.78, 1.0], "roughness": 0.88},
            {"name": "tp_book_gold",     "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.30, "metallic": 0.85},
            {"name": "tp_book_pageline", "rgba": [0.74, 0.69, 0.58, 1.0], "roughness": 0.90, "tint": [0.74, 0.70, 0.60]},
        ],
        donor_map={
            "tp_book_cover":    "ceramic_cream",
            "tp_book_pages":    "ceramic_cream",
            "tp_book_gold":     "gold_ornate",
            "tp_book_pageline": "ceramic_cream",
        },
        size_units=25,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
