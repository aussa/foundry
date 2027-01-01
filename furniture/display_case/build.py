from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Glass-top merchant shop showcase: wooden base cabinet, velvet display bed, brass corner frames, and translucent glass hood
add_box(bm, uv_layer, (1.160, 0.620, 0.720), (0.0, 0.0, 0.360), mat_idx=0, bevel=0.008, uv_scale=1.6)
add_box(bm, uv_layer, (1.120, 0.580, 0.024), (0.0, 0.0, 0.732), mat_idx=1, uv_scale=2.0)
# 4 slender brass corner posts + top perimeter frame + translucent glass display hood
for sx in (-0.55, 0.55):
    for sy in (-0.28, 0.28):
        add_box(bm, uv_layer, (0.024, 0.024, 0.340), (sx, sy, 0.890), mat_idx=2, uv_scale=4.0)
add_box(bm, uv_layer, (1.130, 0.590, 0.022), (0.0, 0.0, 1.060), mat_idx=2, uv_scale=3.0)
add_box(bm, uv_layer, (1.090, 0.550, 0.320), (0.0, 0.0, 0.895), mat_idx=3, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="display_case",
        materials=[
            {"name": "tp_dcase_wood",   "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.78},
            {"name": "tp_dcase_velvet", "rgba": [0.58, 0.14, 0.16, 1.0], "roughness": 0.90, "tint": [0.66, 0.16, 0.18]},
            {"name": "tp_dcase_brass",  "rgba": [0.80, 0.62, 0.20, 1.0], "roughness": 0.26, "metallic": 0.88},
            {"name": "tp_dcase_glass",  "rgba": [0.84, 0.92, 0.96, 1.0], "roughness": 0.04, "alpha": 0.24, "ior": 1.50},
        ],
        donor_map={
            "tp_dcase_wood":   "wood_dark",
            "tp_dcase_velvet": "ceramic_cream",
            "tp_dcase_brass":  "gold_ornate",
            "tp_dcase_glass":  "glass_smooth",
        },
        size_units=116,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
