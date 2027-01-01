from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Modular 2.0 x 2.0 wooden floorboards section: 3 crosswise dark timber joists supporting 8 individual beveled floorboards
# 1. 3 crosswise under-floor support joists (z = 0..0.06)
for sy in (-0.82, 0.0, 0.82):
    add_box(bm, uv_layer, (1.98, 0.09, 0.06), (0.0, sy, 0.03), mat_idx=1, uv_scale=1.5)

# 2. 8 beveled wooden floorboards resting on the joists (z = 0.06..0.10) with subtle organic height/seam variation
n_boards = 8
bw = 2.00 / n_boards
for i in range(n_boards):
    bx = -1.00 + (i + 0.5) * bw
    # Split every other board into 2 staggered plank lengths for authentic floorboard joints
    if i % 2 == 0:
        add_box(bm, uv_layer, (bw - 0.008, 1.99, 0.040), (bx, 0.0, 0.080), mat_idx=0, bevel=0.004, uv_scale=1.5)
    else:
        split_y = -0.25 if i % 4 == 1 else 0.30
        len1 = split_y + 1.00 - 0.006
        len2 = 1.00 - split_y - 0.006
        add_box(bm, uv_layer, (bw - 0.008, len1, 0.040), (bx, -1.00 + len1 * 0.5, 0.081), mat_idx=0, bevel=0.004, uv_scale=1.5)
        add_box(bm, uv_layer, (bw - 0.008, len2, 0.040), (bx,  1.00 - len2 * 0.5, 0.079), mat_idx=0, bevel=0.004, uv_scale=1.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="floor_plank_wood",
        materials=[
            {"name": "tp_fplk_wood",  "rgba": [0.46, 0.30, 0.17, 1.0], "roughness": 0.78},
            {"name": "tp_fplk_joist", "rgba": [0.30, 0.18, 0.10, 1.0], "roughness": 0.84},
        ],
        donor_map={
            "tp_fplk_wood":  "wood_plank",
            "tp_fplk_joist": "wood_dark",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
