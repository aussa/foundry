from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Decorative modular stone wall cornice / trim molding strip (2.0w x 0.24d x 0.28h) with stepped ledges and classical dentil blocks
# 1. Rear wall-flush mounting strip & stepped cornice courses
add_box(bm, uv_layer, (2.00, 0.12, 0.08), (0.0,  0.00, 0.04), mat_idx=0, bevel=0.008, uv_scale=1.5)
add_box(bm, uv_layer, (2.00, 0.18, 0.08), (0.0, -0.03, 0.12), mat_idx=0, bevel=0.008, uv_scale=1.5)
add_box(bm, uv_layer, (2.00, 0.24, 0.09), (0.0, -0.06, 0.235), mat_idx=1, bevel=0.012, uv_scale=1.5)

# 2. Row of 10 classical carved dentil blocks tucked cleanly under the upper cornice overhang
for i in range(10):
    dx = -0.90 + i * 0.20
    add_box(bm, uv_layer, (0.10, 0.08, 0.055), (dx, -0.10, 0.165), mat_idx=1, bevel=0.004, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="trim_molding",
        materials=[
            {"name": "tp_trim_stone", "rgba": [0.42, 0.41, 0.39, 1.0], "roughness": 0.88},
            {"name": "tp_trim_light", "rgba": [0.50, 0.49, 0.46, 1.0], "roughness": 0.86, "tint": [0.90, 0.88, 0.84]},
        ],
        donor_map={
            "tp_trim_stone": "stone_dark",
            "tp_trim_light": "stone_dark",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
