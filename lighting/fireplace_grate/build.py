from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Forged iron fireplace log grate cradle with 5 curved U-bars, 4 stubby feet, and 2 stacked firewood logs resting on the grate
# 4 feet + 2 longitudinal iron runner bars
for sx in (-0.30, 0.30):
    for sy in (-0.16, 0.16):
        add_box(bm, uv_layer, (0.028, 0.028, 0.110), (sx, sy, 0.055), mat_idx=0, uv_scale=4.0)
for sy in (-0.16, 0.16):
    add_box(bm, uv_layer, (0.680, 0.024, 0.024), (0.0, sy, 0.105), mat_idx=0, uv_scale=3.0)

# 5 curved iron cradle ribs spanning across Y
for rx in (-0.28, -0.14, 0.00, 0.14, 0.28):
    add_tube(bm, uv_layer, [(rx, -0.22, 0.22), (rx, -0.18, 0.105), (rx, 0.18, 0.105), (rx, 0.22, 0.22)], 0.011, segs=6, samples=8, mat_idx=0)

# 3 firewood logs settled firmly onto the dipped curved iron cradle bars (z = 0.142 -> bottom at 0.098 touching bars!)
add_tube(bm, uv_layer, [(-0.34, -0.072, 0.142), (0.34, -0.058, 0.142)], 0.044, segs=8, samples=3, mat_idx=1)
add_tube(bm, uv_layer, [(-0.32,  0.068, 0.142), (0.33,  0.078, 0.142)], 0.044, segs=8, samples=3, mat_idx=1)
add_tube(bm, uv_layer, [(-0.31, -0.015, 0.188), (0.31,  0.018, 0.188)], 0.042, segs=8, samples=3, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="fireplace_grate",
        materials=[
            {"name": "tp_fgrate_iron", "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.48, "metallic": 0.85},
            {"name": "tp_fgrate_log",  "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_fgrate_iron": "iron_forged",
            "tp_fgrate_log":  "wood_dark",
        },
        size_units=70,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
