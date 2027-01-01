from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# End-of-track minecart wooden buffer stopper: short rail section with angled timber A-frame braces, heavy horizontal bumper beam, and iron straps
# 1. 3 sleeper ties + short iron rails (y = -0.45..+0.45)
for ty in (-0.32, 0.0, 0.32):
    add_box(bm, uv_layer, (0.96, 0.13, 0.055), (0.0, ty, 0.0275), mat_idx=0, bevel=0.005, uv_scale=2.0)
for sx in (-0.31, 0.31):
    add_box(bm, uv_layer, (0.045, 0.96, 0.055), (sx, 0.0, 0.082), mat_idx=1, uv_scale=2.0)

# 2. Angled timber A-frame buffer struts on left & right (x = ±0.31)
for sx in (-0.31, 0.31):
    add_tube(bm, uv_layer, [(sx, -0.34, 0.08), (sx, 0.14, 0.54)], 0.048, segs=6, samples=2, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.40, 0.08), (sx, 0.14, 0.54)], 0.048, segs=6, samples=2, mat_idx=0)

# 3. Heavy horizontal wooden bumper beam + forged iron impact straps (z = 0.50, y = 0.08)
add_box(bm, uv_layer, (0.96, 0.14, 0.16), (0.0, 0.08, 0.50), mat_idx=0, bevel=0.010, uv_scale=2.0)
for sx in (-0.31, 0.31):
    add_box(bm, uv_layer, (0.07, 0.155, 0.175), (sx, 0.08, 0.50), mat_idx=1, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rail_bumper",
        materials=[
            {"name": "tp_rbmp_wood", "rgba": [0.36, 0.23, 0.13, 1.0], "roughness": 0.82},
            {"name": "tp_rbmp_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_rbmp_wood": "wood_dark",
            "tp_rbmp_iron": "iron_forged",
        },
        size_units=105,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
