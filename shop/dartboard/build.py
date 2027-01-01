from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall-mounted tavern dartboard (vertical disc facing -Y) with concentric rings, dark wood rim, iron hanging loop, and 3 feathered darts stuck into the board
cz = 0.24
# Main circular wooden backing & target face (cylinder along Y)
add_tube(bm, uv_layer, [(0.0, 0.022, cz), (0.0, -0.018, cz)], 0.225, segs=24, samples=2, mat_idx=0)
# Concentric colored target rings protruding slightly on front (-Y)
for r, dy, mat in (
    (0.195, -0.020, 1),  # cream outer ring
    (0.150, -0.022, 2),  # crimson ring
    (0.105, -0.024, 1),  # cream inner ring
    (0.060, -0.026, 2),  # crimson inner
    (0.022, -0.028, 3),  # gold bullseye
):
    add_tube(bm, uv_layer, [(0.0, -0.016, cz), (0.0, dy, cz)], r, segs=22, samples=2, mat_idx=mat)

# Iron hanging loop at top
add_tube(bm, uv_layer, [(-0.018, 0.01, cz + 0.220), (0.0, 0.01, cz + 0.252), (0.018, 0.01, cz + 0.220)], 0.005, segs=6, samples=6, mat_idx=4)

# 3 feathered brass-tipped darts stuck into the front (-Y) face of the board
darts = [
    ( 0.010, cz + 0.008,  0.02,  0.015, 2),  # bullseye!
    (-0.085, cz + 0.065, -0.03,  0.020, 5),  # upper left
    ( 0.070, cz - 0.090,  0.025, -0.015, 2), # lower right
]
for dx, dz, tx, tz, fmat in darts:
    # Steel needle & brass barrel
    add_tube(bm, uv_layer, [(dx, -0.022, dz), (dx + tx * 0.4, -0.085, dz + tz * 0.4)], [0.002, 0.0045], segs=6, samples=2, mat_idx=3)
    # Wooden shaft
    add_tube(bm, uv_layer, [(dx + tx * 0.4, -0.085, dz + tz * 0.4), (dx + tx, -0.145, dz + tz)], 0.0028, segs=6, samples=2, mat_idx=0)
    # Crossed flights at tail
    fx, fy, fz = dx + tx, -0.142, dz + tz
    add_box(bm, uv_layer, (0.028, 0.030, 0.002), (fx, fy, fz), mat_idx=fmat, uv_scale=6.0)
    add_box(bm, uv_layer, (0.002, 0.030, 0.028), (fx, fy, fz), mat_idx=fmat, uv_scale=6.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="dartboard",
        materials=[
            {"name": "tp_dart_wood",  "rgba": [0.30, 0.18, 0.10, 1.0], "roughness": 0.78},
            {"name": "tp_dart_cream", "rgba": [0.86, 0.80, 0.66, 1.0], "roughness": 0.86, "tint": [0.92, 0.86, 0.72]},
            {"name": "tp_dart_red",   "rgba": [0.66, 0.14, 0.14, 1.0], "roughness": 0.80, "tint": [0.78, 0.18, 0.16]},
            {"name": "tp_dart_brass", "rgba": [0.80, 0.64, 0.24, 1.0], "roughness": 0.30, "metallic": 0.88},
            {"name": "tp_dart_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.85},
            {"name": "tp_dart_green", "rgba": [0.18, 0.48, 0.22, 1.0], "roughness": 0.75, "tint": [0.24, 0.60, 0.28]},
        ],
        donor_map={
            "tp_dart_wood":  "wood_dark",
            "tp_dart_cream": "ceramic_cream",
            "tp_dart_red":   "ceramic_cream",
            "tp_dart_brass": "gold_band",
            "tp_dart_iron":  "iron_forged",
            "tp_dart_green": "ceramic_cream",
        },
        size_units=48,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
