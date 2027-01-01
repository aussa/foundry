from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Modular porch/staircase wooden balustrade (2.0w x 0.94h): 2 sturdy newel end posts with pyramid caps,
# top handrail, bottom rail, and 7 turned wooden balusters
# 2 heavy newel end posts at x = ±0.94
for sx in (-0.94, 0.94):
    add_box(bm, uv_layer, (0.12, 0.12, 0.94), (sx, 0.0, 0.47), mat_idx=0, bevel=0.008, uv_scale=2.0)
    add_lathe(bm, uv_layer, [(0.002, 0.94), (0.075, 0.94), (0.075, 0.97), (0.002, 1.02)], segs=4, mat_idx=0, center=(sx, 0.0, 0.0))

# Top molded handrail & bottom rail
add_box(bm, uv_layer, (1.88, 0.095, 0.065), (0.0, 0.0, 0.88), mat_idx=1, bevel=0.010, uv_scale=1.8)
add_box(bm, uv_layer, (1.88, 0.075, 0.055), (0.0, 0.0, 0.14), mat_idx=0, bevel=0.006, uv_scale=1.8)

# 7 turned wooden balusters spanning cleanly between bottom rail (z=0.16) and top handrail (z=0.86)
bal_prof = [(0.024, 0.16), (0.028, 0.24), (0.018, 0.36), (0.028, 0.51), (0.018, 0.66), (0.028, 0.78), (0.024, 0.86)]
for i in range(7):
    bx = -0.69 + i * 0.23
    add_lathe(bm, uv_layer, bal_prof, segs=8, mat_idx=1, center=(bx, 0.0, 0.0))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="railing_wood",
        materials=[
            {"name": "tp_rwood_dark",  "rgba": [0.34, 0.20, 0.11, 1.0], "roughness": 0.78},
            {"name": "tp_rwood_light", "rgba": [0.48, 0.31, 0.17, 1.0], "roughness": 0.74},
        ],
        donor_map={
            "tp_rwood_dark":  "wood_dark",
            "tp_rwood_light": "wood_plank",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
