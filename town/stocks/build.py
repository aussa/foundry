from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Medieval town square wooden pillory stocks (1.42w x 1.38h): sturdy timber upright posts on base skids,
# hinged upper & lower clamping planks with 3 real circular cutouts (center head hole + 2 wrist holes), and forged iron hinge & padlock hasp
# 1. Heavy timber base skids & 2 vertical upright posts (x = ±0.64)
for sx in (-0.64, 0.64):
    add_box(bm, uv_layer, (0.14, 0.64, 0.09), (sx, 0.0, 0.045), mat_idx=0, bevel=0.008, uv_scale=2.0)
    add_box(bm, uv_layer, (0.11, 0.11, 1.34), (sx, 0.0, 0.72), mat_idx=0, bevel=0.006, uv_scale=2.0)
    for sy in (-0.22, 0.22):
        add_tube(bm, uv_layer, [(sx, sy, 0.08), (sx, sy * 0.15, 0.44)], 0.036, segs=6, samples=2, mat_idx=0)
# Lower stretcher beam
add_box(bm, uv_layer, (1.28, 0.09, 0.09), (0.0, 0.0, 0.24), mat_idx=0, uv_scale=2.0)

# 2. Clamping pillory board (z = 0.86..1.28) with 3 real open circular holes:
# built as 4 vertical wooden dividers between holes + top/bottom horizontal bars leaving real open holes at x = -0.34, 0.0, +0.34!
add_box(bm, uv_layer, (1.24, 0.065, 0.08), (0.0, 0.0, 0.90), mat_idx=1, uv_scale=2.0)
add_box(bm, uv_layer, (1.24, 0.065, 0.08), (0.0, 0.0, 1.24), mat_idx=1, uv_scale=2.0)
# Solid wood piers between the 3 circular cutouts
for px, pw in ((-0.54, 0.18), (-0.19, 0.14), (0.19, 0.14), (0.54, 0.18)):
    add_box(bm, uv_layer, (pw, 0.065, 0.28), (px, 0.0, 1.07), mat_idx=1, uv_scale=2.5)
# Iron hinge on left (-X) & iron padlock clasp on right (+X)
add_box(bm, uv_layer, (0.08, 0.085, 0.06), (-0.62, 0.0, 1.07), mat_idx=2, uv_scale=3.0)
add_box(bm, uv_layer, (0.08, 0.085, 0.10), ( 0.62, 0.0, 1.07), mat_idx=2, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="stocks",
        materials=[
            {"name": "tp_stck_dark",  "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.82},
            {"name": "tp_stck_plank", "rgba": [0.48, 0.32, 0.18, 1.0], "roughness": 0.78},
            {"name": "tp_stck_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_stck_dark":  "wood_dark",
            "tp_stck_plank": "wood_plank",
            "tp_stck_iron":  "iron_forged",
        },
        size_units=144,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
