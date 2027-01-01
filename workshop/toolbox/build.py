from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Open wooden carpenter's toolbox caddy: hollow wooden tote with taller gable end panels, central dowel carrying handle,
# and a small hammer + chisel resting inside on the bottom floor
# 1. Hollow tote base & side walls (0.38w x 0.20d x 0.11h)
add_box(bm, uv_layer, (0.380, 0.200, 0.014), (0.0, 0.0, 0.007), mat_idx=0, uv_scale=3.0)
for sy in (-0.093, 0.093):
    add_box(bm, uv_layer, (0.380, 0.014, 0.100), (0.0, sy, 0.064), mat_idx=0, uv_scale=3.0)
# Taller gable end panels (x = ±0.183, z = 0.014..0.215)
for sx in (-0.183, 0.183):
    add_box(bm, uv_layer, (0.014, 0.180, 0.110), (sx, 0.0, 0.069), mat_idx=0, uv_scale=3.0)
    add_box(bm, uv_layer, (0.014, 0.100, 0.095), (sx, 0.0, 0.168), mat_idx=0, uv_scale=3.0)
# Central round wooden carrying handle dowel spanning between end panels (z = 0.195)
add_tube(bm, uv_layer, [(-0.185, 0.0, 0.195), (0.185, 0.0, 0.195)], 0.013, segs=10, samples=2, mat_idx=1)

# 2. Small carpenter's hammer resting inside on the floor (z = 0.030)
add_tube(bm, uv_layer, [(-0.14, -0.042, 0.026), (0.12, -0.032, 0.026)], 0.011, segs=8, samples=2, mat_idx=1)
add_box(bm, uv_layer, (0.032, 0.072, 0.028), (0.09, -0.034, 0.028), mat_idx=2, bevel=0.003, uv_scale=4.0)
# Small chisel resting beside it (z = 0.024)
add_tube(bm, uv_layer, [(-0.13, 0.042, 0.024), (-0.02, 0.048, 0.024)], 0.010, segs=8, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(-0.02, 0.048, 0.024), (0.11, 0.054, 0.024)], [(0.004, 0.008), (0.002, 0.011)], segs=6, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="toolbox",
        materials=[
            {"name": "tp_tbox_wood",   "rgba": [0.44, 0.28, 0.15, 1.0], "roughness": 0.78},
            {"name": "tp_tbox_handle", "rgba": [0.34, 0.20, 0.11, 1.0], "roughness": 0.74},
            {"name": "tp_tbox_iron",   "rgba": [0.24, 0.26, 0.29, 1.0], "roughness": 0.42, "metallic": 0.88},
        ],
        donor_map={
            "tp_tbox_wood":   "wood_plank",
            "tp_tbox_handle": "wood_dark",
            "tp_tbox_iron":   "iron_forged",
        },
        size_units=40,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
