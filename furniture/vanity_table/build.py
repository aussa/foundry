from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden dressing vanity table: 4 slender legs, twin drawers with brass pulls, and upright framed vanity mirror
for sx in (-0.48, 0.48):
    for sy in (-0.22, 0.22):
        add_box(bm, uv_layer, (0.048, 0.048, 0.740), (sx, sy, 0.370), mat_idx=0, bevel=0.004, uv_scale=2.0)
add_box(bm, uv_layer, (1.060, 0.540, 0.040), (0.0, 0.0, 0.760), mat_idx=1, bevel=0.006, uv_scale=1.8)
add_box(bm, uv_layer, (0.980, 0.460, 0.140), (0.0, 0.0, 0.670), mat_idx=0, bevel=0.004, uv_scale=2.0)
# Twin drawer fronts + brass knobs on -Y
for dx in (-0.24, 0.24):
    add_box(bm, uv_layer, (0.420, 0.020, 0.105), (dx, -0.235, 0.670), mat_idx=1, bevel=0.004, uv_scale=2.5)
    add_sphere(bm, uv_layer, (dx, -0.252, 0.670), 0.014, segs=8, rings=4, mat_idx=2)

# Upright framed mirror mounted at the back (+Y) of the vanity
add_box(bm, uv_layer, (0.560, 0.032, 0.640), (0.0, 0.210, 1.100), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.460, 0.014, 0.540), (0.0, 0.194, 1.100), mat_idx=3, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="vanity_table",
        materials=[
            {"name": "tp_vanity_body",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_vanity_top",   "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.74},
            {"name": "tp_vanity_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
            {"name": "tp_vanity_glass", "rgba": [0.88, 0.92, 0.95, 1.0], "roughness": 0.02, "metallic": 1.00, "tint": [0.92, 0.95, 0.98]},
        ],
        donor_map={
            "tp_vanity_body":  "wood_dark",
            "tp_vanity_top":   "wood_plank",
            "tp_vanity_brass": "gold_ornate",
            "tp_vanity_glass": "ceramic_cream",
        },
        size_units=142,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
