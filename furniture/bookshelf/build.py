from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall wooden bookcase: heavy crown molding, backboard, side walls, and 5 open shelves
add_box(bm, uv_layer, (1.060, 0.024, 1.880), (0.0,  0.178, 0.940), mat_idx=0, uv_scale=1.4)
for sx in (-0.515, 0.515):
    add_box(bm, uv_layer, (0.044, 0.380, 1.880), (sx, 0.0, 0.940), mat_idx=0, bevel=0.004, uv_scale=1.4)
# Crown cornice & base plinth
add_box(bm, uv_layer, (1.140, 0.440, 0.065), (0.0, -0.01, 1.912), mat_idx=0, bevel=0.008, uv_scale=1.6)
add_box(bm, uv_layer, (1.100, 0.410, 0.080), (0.0, -0.01, 0.040), mat_idx=0, bevel=0.005, uv_scale=1.6)
# 5 interior shelves
for sz in (0.10, 0.46, 0.82, 1.18, 1.54):
    add_box(bm, uv_layer, (1.000, 0.350, 0.032), (0.0, 0.00, sz), mat_idx=1, bevel=0.003, uv_scale=1.8)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bookshelf",
        materials=[
            {"name": "tp_bshelf_frame", "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_bshelf_shelf", "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.76},
        ],
        donor_map={
            "tp_bshelf_frame": "wood_dark",
            "tp_bshelf_shelf": "wood_plank",
        },
        size_units=195,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
