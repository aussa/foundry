from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Modular raised cobblestone street curb segment (2.0w x 0.46d x 0.18h): 5 beveled granite curb stones + lower drainage gutter cobbles
# 5 heavy beveled granite curb blocks along X (-1.0..+1.0)
for i in range(5):
    cx = -0.80 + i * 0.40
    mat = 0 if i % 2 == 0 else 1
    add_box(bm, uv_layer, (0.392, 0.26, 0.18 + (i % 2) * 0.006), (cx, 0.08, 0.09), mat_idx=mat, bevel=0.016, uv_scale=1.8)
# Lower cobblestone gutter apron along the street side (-Y)
for i in range(8):
    gx = -0.875 + i * 0.25
    add_box(bm, uv_layer, (0.242, 0.20, 0.06), (gx, -0.14, 0.03), mat_idx=1 if i % 2 == 0 else 0, bevel=0.010, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cobblestone_curb",
        materials=[
            {"name": "tp_curb_light", "rgba": [0.46, 0.45, 0.43, 1.0], "roughness": 0.90, "tint": [0.92, 0.90, 0.86]},
            {"name": "tp_curb_dark",  "rgba": [0.36, 0.36, 0.37, 1.0], "roughness": 0.90, "tint": [0.76, 0.76, 0.78]},
        ],
        donor_map={
            "tp_curb_light": "stone_dark",
            "tp_curb_dark":  "stone_dark",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
