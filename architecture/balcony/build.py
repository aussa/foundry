from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Projecting castle/town stone balcony (2.20w x 1.05d): 3 carved stone corbel brackets underneath,
# thick cantilevered flagstone deck, and a wrought-iron & stone-post balustrade wrapping 3 sides (open at +Y wall side)
# 1. 3 carved stone corbel support brackets underneath (z=0..0.46)
for sx in (-0.82, 0.0, 0.82):
    add_box(bm, uv_layer, (0.20, 0.32, 0.46), (sx,  0.34, 0.23), mat_idx=1, bevel=0.012, uv_scale=1.5)
    add_box(bm, uv_layer, (0.20, 0.60, 0.28), (sx,  0.14, 0.32), mat_idx=1, bevel=0.012, uv_scale=1.5)
    add_box(bm, uv_layer, (0.20, 0.88, 0.16), (sx, -0.02, 0.38), mat_idx=1, bevel=0.012, uv_scale=1.5)

# 2. Heavy cantilevered stone deck slab (z=0.46..0.60)
add_box(bm, uv_layer, (2.20, 1.04, 0.14), (0.0, 0.0, 0.53), mat_idx=0, bevel=0.014, uv_scale=1.2)

# 3. 4 corner stone balustrade posts (front-left, front-right, back-left, back-right)
for sx in (-1.00, 1.00):
    for sy in (-0.42, 0.42):
        add_box(bm, uv_layer, (0.16, 0.16, 0.88), (sx, sy, 1.04), mat_idx=1, bevel=0.010, uv_scale=1.6)
        add_box(bm, uv_layer, (0.20, 0.20, 0.06), (sx, sy, 1.50), mat_idx=1, bevel=0.010, uv_scale=1.6)

# 4. Wrought-iron top & bottom rails + vertical iron pickets wrapping the front (-Y) and both sides (±X)
# Front (-Y = -0.42)
add_box(bm, uv_layer, (1.92, 0.045, 0.045), (0.0, -0.42, 1.42), mat_idx=2, uv_scale=3.0)
add_box(bm, uv_layer, (1.92, 0.040, 0.035), (0.0, -0.42, 0.72), mat_idx=2, uv_scale=3.0)
for i in range(9):
    px = -0.80 + i * 0.20
    add_tube(bm, uv_layer, [(px, -0.42, 0.60), (px, -0.42, 1.42)], 0.012, segs=6, samples=2, mat_idx=2)
# Left & right sides (x = ±1.00)
for sx in (-1.00, 1.00):
    add_box(bm, uv_layer, (0.045, 0.76, 0.045), (sx, 0.0, 1.42), mat_idx=2, uv_scale=3.0)
    add_box(bm, uv_layer, (0.040, 0.76, 0.035), (sx, 0.0, 0.72), mat_idx=2, uv_scale=3.0)
    for py in (-0.20, 0.0, 0.20):
        add_tube(bm, uv_layer, [(sx, py, 0.60), (sx, py, 1.42)], 0.012, segs=6, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="balcony",
        materials=[
            {"name": "tp_balc_stone", "rgba": [0.44, 0.43, 0.41, 1.0], "roughness": 0.88},
            {"name": "tp_balc_trim",  "rgba": [0.35, 0.35, 0.34, 1.0], "roughness": 0.86, "tint": [0.80, 0.80, 0.78]},
            {"name": "tp_balc_iron",  "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_balc_stone": "stone_dark",
            "tp_balc_trim":  "stone_dark",
            "tp_balc_iron":  "iron_forged",
        },
        size_units=220,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
