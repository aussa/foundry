from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Genuinely hollow iron-banded wooden ore minecart on a forged iron chassis with 4 flanged rail wheels & axles
# 1. 4 flanged iron rail wheels (r=0.14) resting on z=0 + 2 axles at y = ±0.34
for sy in (-0.34, 0.34):
    add_tube(bm, uv_layer, [(-0.36, sy, 0.14), (0.36, sy, 0.14)], 0.022, segs=8, samples=2, mat_idx=1)
    for sx in (-0.31, 0.31):
        add_tube(bm, uv_layer, [(sx - 0.025, sy, 0.14), (sx + 0.025, sy, 0.14)], 0.135, segs=14, samples=2, mat_idx=1)
        # Inner wheel flange
        fl_x = sx + (-0.028 if sx > 0 else 0.028)
        add_tube(bm, uv_layer, [(fl_x - 0.008, sy, 0.14), (fl_x + 0.008, sy, 0.14)], 0.155, segs=14, samples=2, mat_idx=1)

# 2. Heavy iron/timber undercarriage chassis frame (z = 0.22..0.28) + front/rear bumpers
add_box(bm, uv_layer, (0.64, 1.04, 0.06), (0.0, 0.0, 0.25), mat_idx=1, uv_scale=2.0)
for sy in (-0.54, 0.54):
    add_box(bm, uv_layer, (0.44, 0.06, 0.08), (0.0, sy, 0.26), mat_idx=1, uv_scale=3.0)

# 3. Genuinely hollow tapered wooden hopper tub (z = 0.28..0.82)
# Bottom floor + 4 thick walls (slightly flared outward)
add_box(bm, uv_layer, (0.70, 1.00, 0.04), (0.0, 0.0, 0.30), mat_idx=0, uv_scale=2.0)
for sx in (-0.35, 0.35):
    add_box(bm, uv_layer, (0.045, 1.04, 0.52), (sx, 0.0, 0.56), mat_idx=0, uv_scale=2.0)
for sy in (-0.50, 0.50):
    add_box(bm, uv_layer, (0.74, 0.045, 0.52), (0.0, sy, 0.56), mat_idx=0, uv_scale=2.0)

# 4. Forged iron corner straps & top rim reinforcement collar
for sx in (-0.37, 0.37):
    for sy in (-0.52, 0.52):
        add_box(bm, uv_layer, (0.055, 0.055, 0.54), (sx, sy, 0.56), mat_idx=1, uv_scale=3.0)
for sx in (-0.36, 0.36):
    add_box(bm, uv_layer, (0.060, 1.06, 0.040), (sx, 0.0, 0.82), mat_idx=1, uv_scale=3.0)
for sy in (-0.51, 0.51):
    add_box(bm, uv_layer, (0.76, 0.060, 0.040), (0.0, sy, 0.82), mat_idx=1, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="minecart",
        materials=[
            {"name": "tp_mcart_wood", "rgba": [0.36, 0.23, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_mcart_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_mcart_wood": "wood_dark",
            "tp_mcart_iron": "iron_forged",
        },
        size_units=115,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
