from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden livestock water trough (1.55w x 0.62d x 0.58h): sturdy timber trestle legs, genuinely hollow heavy plank trough,
# iron corner straps, and translucent blue-teal drinking water inside
# 1. 4 sturdy splayed trestle legs (z = 0..0.24)
for sx in (-0.58, 0.58):
    for sy in (-0.22, 0.22):
        add_box(bm, uv_layer, (0.075, 0.075, 0.24), (sx, sy, 0.12), mat_idx=0, uv_scale=2.0)
    add_box(bm, uv_layer, (0.075, 0.54, 0.075), (sx, 0.0, 0.20), mat_idx=0, uv_scale=2.0)

# 2. Hollow wooden trough basin (z = 0.22..0.58)
add_box(bm, uv_layer, (1.52, 0.56, 0.045), (0.0, 0.0, 0.242), mat_idx=0, uv_scale=1.8)
for sy in (-0.26, 0.26):
    add_box(bm, uv_layer, (1.54, 0.048, 0.34), (0.0, sy, 0.41), mat_idx=0, uv_scale=1.8)
for sx in (-0.75, 0.75):
    add_box(bm, uv_layer, (0.048, 0.52, 0.34), (sx, 0.0, 0.41), mat_idx=0, uv_scale=1.8)

# 3. 2 forged iron reinforcement straps wrapping the trough + translucent drinking water inside (z = 0.50)
for sx in (-0.52, 0.52):
    add_box(bm, uv_layer, (0.036, 0.585, 0.36), (sx, 0.0, 0.405), mat_idx=1, uv_scale=3.0)
add_box(bm, uv_layer, (1.44, 0.47, 0.014), (0.0, 0.0, 0.50), mat_idx=2, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="trough_water",
        materials=[
            {"name": "tp_trgh_wood",  "rgba": [0.40, 0.26, 0.14, 1.0], "roughness": 0.82},
            {"name": "tp_trgh_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
            {"name": "tp_trgh_water", "rgba": [0.20, 0.58, 0.72, 0.68], "roughness": 0.06, "alpha": 0.68, "ior": 1.33, "tint": [0.24, 0.68, 0.82]},
        ],
        donor_map={
            "tp_trgh_wood":  "wood_plank",
            "tp_trgh_iron":  "iron_forged",
            "tp_trgh_water": "glass_smooth",
        },
        size_units=156,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
