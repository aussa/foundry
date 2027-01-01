from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Neat lumberyard stack of rough-sawn cut timber planks with spacer stickers between tiers and subtle organic length/position variation
# 3 tiers of 4 planks each, separated by thin crosswise drying stickers
z_cur = 0.0
for tier in range(3):
    # 2 crosswise drying stickers underneath each tier
    for sx in (-0.42, 0.42):
        add_box(bm, uv_layer, (0.040, 0.56, 0.022), (sx, 0.0, z_cur + 0.011), mat_idx=1, uv_scale=2.5)
    z_cur += 0.022
    # 4 cut planks resting directly on the stickers
    n_planks = 4 if tier < 2 else 3
    for i in range(n_planks):
        py = -0.21 + i * 0.145 + (0.05 if tier == 2 else 0.0)
        px = ((tier * 3 + i * 5) % 5 - 2) * 0.018
        plen = 1.24 + ((tier + i) % 3) * 0.04
        add_box(bm, uv_layer, (plen, 0.125, 0.036), (px, py, z_cur + 0.018), mat_idx=0, uv_scale=2.0)
    z_cur += 0.036
'''


def build():
    build_asset(
        out_dir=HERE,
        name="plank_stack",
        materials=[
            {"name": "tp_pstk_wood", "rgba": [0.54, 0.37, 0.20, 1.0], "roughness": 0.80},
            {"name": "tp_pstk_dark", "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.84},
        ],
        donor_map={
            "tp_pstk_wood": "wood_plank",
            "tp_pstk_dark": "wood_dark",
        },
        size_units=132,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
