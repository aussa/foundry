from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cushioned wooden armchair: 4 sturdy legs, upholstered crimson seat & backrest cushions, curved wooden armrests
for sx in (-0.24, 0.24):
    for sy in (-0.24, 0.24):
        add_box(bm, uv_layer, (0.048, 0.048, 0.440), (sx, sy, 0.220), mat_idx=0, bevel=0.004, uv_scale=2.0)
# Rear backrest posts rising to z=0.96
for sx in (-0.24, 0.24):
    add_box(bm, uv_layer, (0.046, 0.046, 0.540), (sx, 0.24, 0.690), mat_idx=0, bevel=0.004, uv_scale=2.0)
    # Armrest posts + horizontal armrest rails
    add_box(bm, uv_layer, (0.042, 0.042, 0.240), (sx, -0.22, 0.560), mat_idx=0, bevel=0.004, uv_scale=2.0)
    add_box(bm, uv_layer, (0.056, 0.520, 0.042), (sx,  0.01, 0.675), mat_idx=0, bevel=0.006, uv_scale=2.0)

# Seat frame + plush upholstered crimson seat & backrest cushions
add_box(bm, uv_layer, (0.540, 0.540, 0.055), (0.0, 0.00, 0.430), mat_idx=0, bevel=0.004, uv_scale=2.0)
add_box(bm, uv_layer, (0.480, 0.480, 0.075), (0.0, -0.01, 0.485), mat_idx=1, bevel=0.018, uv_scale=2.0)
add_box(bm, uv_layer, (0.460, 0.075, 0.440), (0.0,  0.22, 0.720), mat_idx=1, bevel=0.016, uv_scale=2.0)
add_box(bm, uv_layer, (0.540, 0.055, 0.055), (0.0,  0.24, 0.955), mat_idx=0, bevel=0.006, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chair_arm",
        materials=[
            {"name": "tp_charm_wood",    "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_charm_cushion", "rgba": [0.62, 0.16, 0.16, 1.0], "roughness": 0.88, "tint": [0.70, 0.18, 0.18]},
        ],
        donor_map={
            "tp_charm_wood":    "wood_dark",
            "tp_charm_cushion": "ceramic_cream",
        },
        size_units=98,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
