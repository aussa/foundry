from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Modular straight wooden-tie iron minecart track (2.0 long along Y, gauge = 0.62m matching minecart wheels!)
# 6 rough timber sleeper ties resting on z = 0..0.055
for i in range(6):
    ty = -0.84 + i * 0.336
    add_box(bm, uv_layer, (0.96, 0.13, 0.055), (0.0, ty, 0.0275), mat_idx=0, bevel=0.006, uv_scale=2.0)

# 2 parallel forged iron I-profile rails resting on top of the ties (z = 0.055..0.115) at x = ±0.31
for sx in (-0.31, 0.31):
    add_box(bm, uv_layer, (0.055, 2.00, 0.016), (sx, 0.0, 0.063), mat_idx=1, uv_scale=2.0)  # base flange
    add_box(bm, uv_layer, (0.032, 2.00, 0.046), (sx, 0.0, 0.092), mat_idx=1, uv_scale=2.0)  # rail head
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rail_straight",
        materials=[
            {"name": "tp_rstr_wood", "rgba": [0.36, 0.23, 0.13, 1.0], "roughness": 0.84},
            {"name": "tp_rstr_iron", "rgba": [0.28, 0.29, 0.32, 1.0], "roughness": 0.42, "metallic": 0.88},
        ],
        donor_map={
            "tp_rstr_wood": "wood_dark",
            "tp_rstr_iron": "iron_forged",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
