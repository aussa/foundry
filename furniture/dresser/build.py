from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden chest of 4 wide drawers with beveled overhanging top, corner feet, and twin brass knobs per drawer
for sx in (-0.44, 0.44):
    for sy in (-0.21, 0.21):
        add_box(bm, uv_layer, (0.065, 0.065, 0.080), (sx, sy, 0.040), mat_idx=0, bevel=0.004, uv_scale=2.0)
add_box(bm, uv_layer, (0.980, 0.500, 0.960), (0.0, 0.0, 0.560), mat_idx=0, bevel=0.006, uv_scale=1.6)
add_box(bm, uv_layer, (1.060, 0.560, 0.045), (0.0, 0.0, 1.062), mat_idx=1, bevel=0.007, uv_scale=1.6)
# 4 wide drawer fronts + twin brass pulls each on -Y
for dz in (0.22, 0.45, 0.68, 0.91):
    add_box(bm, uv_layer, (0.860, 0.024, 0.190), (0.0, -0.256, dz), mat_idx=1, bevel=0.005, uv_scale=2.0)
    for kx in (-0.24, 0.24):
        add_sphere(bm, uv_layer, (kx, -0.278, dz), 0.017, segs=8, rings=4, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="dresser",
        materials=[
            {"name": "tp_dres_body",  "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_dres_front", "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.76},
            {"name": "tp_dres_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_dres_body":  "wood_dark",
            "tp_dres_front": "wood_plank",
            "tp_dres_brass": "gold_ornate",
        },
        size_units=108,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
