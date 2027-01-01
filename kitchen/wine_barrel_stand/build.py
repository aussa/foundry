from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Sturdy wooden cradle stand for a horizontal wine barrel: twin curved saddle frames joined by heavy stretchers
for sx in (-0.280, 0.280):
    # Two vertical legs + angled cradle arms forming a U-saddle
    add_box(bm, uv_layer, (0.065, 0.075, 0.420), (sx, -0.240, 0.210), mat_idx=0, bevel=0.004, uv_scale=2.0)
    add_box(bm, uv_layer, (0.065, 0.075, 0.420), (sx,  0.240, 0.210), mat_idx=0, bevel=0.004, uv_scale=2.0)
    add_box(bm, uv_layer, (0.060, 0.480, 0.085), (sx,  0.000, 0.220), mat_idx=0, bevel=0.004, uv_scale=2.0)
# Twin longitudinal bottom stretchers connecting the two saddle frames
for sy in (-0.240, 0.240):
    add_box(bm, uv_layer, (0.620, 0.055, 0.065), (0.0, sy, 0.110), mat_idx=0, bevel=0.004, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wine_barrel_stand",
        materials=[
            {"name": "tp_bstand_wood", "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.82, "wrap": "mirror"},
        ],
        donor_map={"tp_bstand_wood": "wood_dark"},
        size_units=68,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
