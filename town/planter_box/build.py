from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden window flower planter box (0.86w x 0.24d x 0.22h): hollow wooden box with forged iron corner straps,
# dark soil bed, lush green foliage, and bright red & yellow flowers
# 1. Hollow wooden planter trough
add_box(bm, uv_layer, (0.86, 0.24, 0.022), (0.0, 0.0, 0.011), mat_idx=0, uv_scale=2.5)
for sy in (-0.11, 0.11):
    add_box(bm, uv_layer, (0.86, 0.022, 0.20), (0.0, sy, 0.12), mat_idx=0, uv_scale=2.5)
for sx in (-0.42, 0.42):
    add_box(bm, uv_layer, (0.022, 0.20, 0.20), (sx, 0.0, 0.12), mat_idx=0, uv_scale=2.5)
# 2 forged iron reinforcement bands
for sx in (-0.30, 0.30):
    add_box(bm, uv_layer, (0.028, 0.252, 0.224), (sx, 0.0, 0.112), mat_idx=1, uv_scale=3.0)
# Soil bed inside
add_box(bm, uv_layer, (0.80, 0.19, 0.14), (0.0, 0.0, 0.11), mat_idx=2, uv_scale=3.0)

# 2. Lush green foliage mounds + bright red & yellow blossoms along the box
for fx, fy, fr in ((-0.28, 0.0, 0.12), (-0.09, 0.02, 0.13), (0.10, -0.02, 0.13), (0.28, 0.0, 0.12)):
    add_sphere(bm, uv_layer, (fx, fy, 0.24), fr, segs=8, rings=5, scale=(1.1, 0.85, 0.80), mat_idx=3)
for bx, by, bz, bmat in (
    (-0.32, -0.04, 0.31, 4), (-0.18, 0.04, 0.33, 5), (-0.04, -0.05, 0.34, 4),
    ( 0.10,  0.03, 0.34, 5), ( 0.24, -0.04, 0.32, 4), ( 0.34,  0.03, 0.30, 5),
):
    add_sphere(bm, uv_layer, (bx, by, bz), 0.036, segs=7, rings=4, mat_idx=bmat)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="planter_box",
        materials=[
            {"name": "tp_pbox_wood",   "rgba": [0.42, 0.27, 0.15, 1.0], "roughness": 0.80},
            {"name": "tp_pbox_iron",   "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
            {"name": "tp_pbox_soil",   "rgba": [0.22, 0.15, 0.10, 1.0], "roughness": 0.95, "tint": [0.30, 0.22, 0.15]},
            {"name": "tp_pbox_leaf",   "rgba": [0.20, 0.46, 0.18, 1.0], "roughness": 0.80, "tint": [0.26, 0.56, 0.22]},
            {"name": "tp_pbox_red",    "rgba": [0.82, 0.18, 0.18, 1.0], "roughness": 0.65, "tint": [0.92, 0.22, 0.22]},
            {"name": "tp_pbox_yellow", "rgba": [0.92, 0.76, 0.16, 1.0], "roughness": 0.65, "tint": [0.98, 0.84, 0.20]},
        ],
        donor_map={
            "tp_pbox_wood":   "wood_plank",
            "tp_pbox_iron":   "iron_forged",
            "tp_pbox_soil":   "wood_dark",
            "tp_pbox_leaf":   "foliage_green",
            "tp_pbox_red":    "ceramic_cream",
            "tp_pbox_yellow": "ceramic_cream",
        },
        size_units=88,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
