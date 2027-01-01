from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate four-poster castle double bed: 4 tall turned posts with gold finials, canopy frame, mattress, crimson quilt & twin pillows
# 4 tall corner posts + gold finials
for sx in (-0.82, 0.82):
    for sy in (-1.04, 1.04):
        add_box(bm, uv_layer, (0.095, 0.095, 2.040), (sx, sy, 1.020), mat_idx=0, bevel=0.008, uv_scale=1.2)
        add_sphere(bm, uv_layer, (sx, sy, 2.085), 0.055, segs=10, rings=5, mat_idx=3)
# Canopy top rails
for sy in (-1.04, 1.04):
    add_box(bm, uv_layer, (1.740, 0.065, 0.075), (0.0, sy, 1.980), mat_idx=0, bevel=0.006, uv_scale=1.4)
for sx in (-0.82, 0.82):
    add_box(bm, uv_layer, (0.065, 2.180, 0.075), (sx, 0.0, 1.980), mat_idx=0, bevel=0.006, uv_scale=1.4)

# Headboard (+Y), footboard (-Y), bed frame, mattress, crimson quilt, and 2 plump pillows
add_box(bm, uv_layer, (1.640, 0.065, 0.820), (0.0,  1.04, 0.860), mat_idx=0, bevel=0.008, uv_scale=1.4)
add_box(bm, uv_layer, (1.640, 0.065, 0.420), (0.0, -1.04, 0.560), mat_idx=0, bevel=0.008, uv_scale=1.4)
add_box(bm, uv_layer, (1.640, 2.080, 0.240), (0.0,  0.00, 0.340), mat_idx=0, bevel=0.006, uv_scale=1.4)
add_box(bm, uv_layer, (1.560, 1.980, 0.220), (0.0,  0.00, 0.560), mat_idx=2, bevel=0.028, uv_scale=1.4)
add_box(bm, uv_layer, (1.600, 1.480, 0.240), (0.0, -0.26, 0.580), mat_idx=1, bevel=0.032, uv_scale=1.4)
for px in (-0.38, 0.38):
    add_sphere(bm, uv_layer, (px, 0.72, 0.73), 0.22, segs=12, rings=6, scale=(1.25, 0.82, 0.38), mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bed_double",
        materials=[
            {"name": "tp_bed_wood",   "rgba": [0.38, 0.22, 0.11, 1.0], "roughness": 0.78},
            {"name": "tp_bed_quilt",  "rgba": [0.62, 0.14, 0.16, 1.0], "roughness": 0.88, "tint": [0.70, 0.16, 0.18]},
            {"name": "tp_bed_linen",  "rgba": [0.92, 0.90, 0.84, 1.0], "roughness": 0.90},
            {"name": "tp_bed_gold",   "rgba": [0.80, 0.62, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_bed_wood":  "wood_dark",
            "tp_bed_quilt": "ceramic_cream",
            "tp_bed_linen": "ceramic_cream",
            "tp_bed_gold":  "gold_ornate",
        },
        size_units=214,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
