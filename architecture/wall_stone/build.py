from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed modular Twilight Princess stone castle wall (2.0w x 0.38d x 2.60h) with varied masonry tints:
# stepped dark-slate base plinth, 6 staggered courses of multi-toned dressed ashlar stone blocks,
# recessed dark mortar core, carved mid-height stringcourse, and stepped beveled cornice cap
# 1. Stepped dark stone base plinth (z = 0..0.38)
add_box(bm, uv_layer, (2.00, 0.46, 0.22), (0.0, 0.0, 0.11), mat_idx=3, bevel=0.015, uv_scale=1.4)
add_box(bm, uv_layer, (2.00, 0.42, 0.16), (0.0, 0.0, 0.30), mat_idx=3, bevel=0.014, uv_scale=1.4)

# 2. Recessed dark mortar core wall (z = 0.38..2.42)
add_box(bm, uv_layer, (1.98, 0.34, 2.04), (0.0, 0.0, 1.40), mat_idx=3, uv_scale=1.2)

# 3. 6 staggered courses of protruding multi-toned dressed ashlar stone blocks (front & back relief)
courses = [
    (0.55, 0.30, [(-0.74, 0.48, 0), (-0.22, 0.50, 1), (0.30, 0.48, 2), (0.78, 0.40, 0)]),
    (0.87, 0.30, [(-0.82, 0.34, 2), (-0.38, 0.48, 0), (0.14, 0.50, 1), (0.68, 0.56, 2)]),
    (1.19, 0.28, [(-0.72, 0.52, 1), (-0.18, 0.50, 2), (0.34, 0.48, 0), (0.80, 0.36, 1)]),
    # Mid stringcourse sits at z = 1.38
    (1.58, 0.30, [(-0.78, 0.40, 0), (-0.28, 0.52, 2), (0.26, 0.50, 1), (0.76, 0.44, 0)]),
    (1.90, 0.30, [(-0.68, 0.60, 2), (-0.10, 0.48, 0), (0.42, 0.48, 1), (0.84, 0.30, 2)]),
    (2.22, 0.28, [(-0.76, 0.44, 1), (-0.24, 0.52, 0), (0.28, 0.48, 2), (0.76, 0.44, 1)]),
]
for rz, rh, blocks in courses:
    for bx, bw, bmat in blocks:
        depth = 0.385 + (0.012 if bmat == 1 else 0.0)
        add_box(bm, uv_layer, (bw - 0.016, depth, rh - 0.014), (bx, 0.0, rz), mat_idx=bmat, bevel=0.012, uv_scale=1.3)

# 4. Carved mid-height stringcourse & stepped beveled cornice cap (z = 2.38..2.60)
add_box(bm, uv_layer, (2.02, 0.44, 0.08), (0.0, 0.0, 1.38), mat_idx=3, bevel=0.010, uv_scale=1.5)
add_box(bm, uv_layer, (2.02, 0.44, 0.08), (0.0, 0.0, 2.42), mat_idx=3, bevel=0.010, uv_scale=1.5)
add_box(bm, uv_layer, (2.04, 0.48, 0.14), (0.0, 0.0, 2.53), mat_idx=1, bevel=0.016, uv_scale=1.3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wall_stone",
        materials=[
            {"name": "tp_wst_base",  "rgba": [0.46, 0.45, 0.43, 1.0], "roughness": 0.90, "tint": [0.92, 0.90, 0.86]},
            {"name": "tp_wst_warm",  "rgba": [0.48, 0.44, 0.39, 1.0], "roughness": 0.88, "tint": [0.84, 0.78, 0.70]},
            {"name": "tp_wst_cool",  "rgba": [0.38, 0.40, 0.42, 1.0], "roughness": 0.90, "tint": [0.74, 0.78, 0.82]},
            {"name": "tp_wst_slate", "rgba": [0.30, 0.31, 0.32, 1.0], "roughness": 0.88, "tint": [0.64, 0.65, 0.68]},
        ],
        donor_map={
            "tp_wst_base":  "stone_dark",
            "tp_wst_warm":  "stone_dark",
            "tp_wst_cool":  "stone_dark",
            "tp_wst_slate": "stone_dark",
        },
        size_units=260,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
