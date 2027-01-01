from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Standing wooden sword/spear weapon rack: twin footed upright posts, bottom trough, and notched upper crossbars
for sx in (-0.52, 0.52):
    add_box(bm, uv_layer, (0.065, 0.440, 0.065), (sx, 0.0, 0.032), mat_idx=0, bevel=0.006, uv_scale=2.0)
    add_box(bm, uv_layer, (0.065, 0.075, 1.240), (sx, 0.0, 0.650), mat_idx=0, bevel=0.006, uv_scale=1.8)
# Bottom butt-rest shelf + two notched weapon-rest crossbars
add_box(bm, uv_layer, (1.060, 0.220, 0.045), (0.0, 0.0, 0.110), mat_idx=1, bevel=0.004, uv_scale=1.8)
for rz in (0.68, 1.12):
    add_box(bm, uv_layer, (1.060, 0.055, 0.065), (0.0, 0.0, rz), mat_idx=1, bevel=0.004, uv_scale=1.8)
    # 5 wooden separator pegs along the crossbar
    for px in (-0.36, -0.18, 0.00, 0.18, 0.36):
        add_box(bm, uv_layer, (0.024, 0.095, 0.032), (px, -0.055, rz), mat_idx=0, bevel=0.003, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="weapon_rack",
        materials=[
            {"name": "tp_wrack_frame", "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_wrack_rail",  "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.78},
        ],
        donor_map={
            "tp_wrack_frame": "wood_dark",
            "tp_wrack_rail":  "wood_plank",
        },
        size_units=128,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
