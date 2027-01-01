from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Two-wheeled wooden merchant hand pushcart: genuinely hollow slatted wooden cargo bed,
# 2 spoked iron-rimmed wooden wheels on an axle, 2 forward pull/push handles, and 2 rear resting legs
# 1. Axle (z = 0.34) & 2 spoked wooden wheels at x = ±0.46
add_tube(bm, uv_layer, [(-0.52, 0.0, 0.34), (0.52, 0.0, 0.34)], 0.024, segs=8, samples=2, mat_idx=1)
for sx in (-0.46, 0.46):
    # Wheel hub + outer wooden/iron rim
    add_tube(bm, uv_layer, [(sx - 0.04, 0.0, 0.34), (sx + 0.04, 0.0, 0.34)], 0.065, segs=10, samples=2, mat_idx=0)
    rim_pts = [(sx, math.cos(2 * math.pi * i / 18) * 0.32, 0.34 + math.sin(2 * math.pi * i / 18) * 0.32) for i in range(19)]
    add_tube(bm, uv_layer, rim_pts, 0.024, segs=6, samples=18, mat_idx=1, cap_start=False, cap_end=False)
    for i in range(8):
        a = 2.0 * math.pi * i / 8.0
        add_tube(bm, uv_layer, [(sx, 0.0, 0.34), (sx, math.cos(a) * 0.31, 0.34 + math.sin(a) * 0.31)], 0.012, segs=5, samples=2, mat_idx=0)

# 2. Hollow wooden cargo bed resting on the axle (z = 0.38..0.76)
add_box(bm, uv_layer, (0.78, 1.18, 0.045), (0.0, 0.0, 0.40), mat_idx=0, uv_scale=2.0)
for sx in (-0.37, 0.37):
    add_box(bm, uv_layer, (0.042, 1.18, 0.34), (sx, 0.0, 0.59), mat_idx=0, uv_scale=2.0)
for sy in (-0.57, 0.57):
    add_box(bm, uv_layer, (0.78, 0.042, 0.34), (0.0, sy, 0.59), mat_idx=0, uv_scale=2.0)

# 3. 2 long forward pull/push shafts (-Y) + 2 rear resting legs (+Y touching z=0)
for sx in (-0.32, 0.32):
    add_tube(bm, uv_layer, [(sx, 0.48, 0.37), (sx, -1.16, 0.42)], 0.024, segs=6, samples=2, mat_idx=0)
    add_box(bm, uv_layer, (0.052, 0.052, 0.38), (sx, 0.46, 0.19), mat_idx=0, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cart_hand",
        materials=[
            {"name": "tp_cart_wood", "rgba": [0.42, 0.27, 0.15, 1.0], "roughness": 0.80},
            {"name": "tp_cart_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_cart_wood": "wood_plank",
            "tp_cart_iron": "iron_forged",
        },
        size_units=175,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
