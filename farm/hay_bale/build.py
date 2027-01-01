from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import random

rng = random.Random(19)

# Tied rectangular golden hay bale (0.96w x 0.48d x 0.42h):
# Built in 3 slightly bulged compressed hay sections separated by 2 recessed twine grooves + dense protruding straw wisps!
for sx, w in [(-0.34, 0.27), (0.0, 0.36), (0.34, 0.27)]:
    add_box(bm, uv_layer, (w, 0.48, 0.42), (sx, 0.0, 0.21), mat_idx=0, bevel=0.032, uv_scale=3.0)

# Compressed waist sections right under the twin hemp twines
for sx in (-0.195, 0.195):
    add_box(bm, uv_layer, (0.045, 0.45, 0.39), (sx, 0.0, 0.205), mat_idx=1, bevel=0.012, uv_scale=3.0)
    # Recessed hemp twine cord wrapped tightly around each groove
    twine_pts = [
        (sx, -0.232, 0.012), (sx, -0.232, 0.402), (sx, 0.232, 0.402),
        (sx, 0.232, 0.012), (sx, -0.232, 0.012),
    ]
    add_tube(bm, uv_layer, twine_pts, 0.010, segs=6, samples=16, mat_idx=2)

# Dense bundles of golden straw stalks protruding from both ends and top edges
for side in (-1.0, 1.0):
    for _ in range(18):
        y = rng.uniform(-0.20, 0.20)
        z = rng.uniform(0.05, 0.37)
        dy = rng.uniform(-0.05, 0.05)
        dz = rng.uniform(-0.04, 0.05)
        ln = rng.uniform(0.06, 0.13)
        add_tube(
            bm, uv_layer,
            [(side * 0.45, y, z), (side * (0.45 + ln * 0.55), y + dy * 0.5, z + dz * 0.5), (side * (0.45 + ln), y + dy, z + dz)],
            [0.012, 0.008, 0.002], segs=4, samples=3, mat_idx=rng.choice([0, 1]),
        )

for _ in range(14):
    x = rng.uniform(-0.42, 0.42)
    y = rng.choice([-0.22, 0.22]) + rng.uniform(-0.02, 0.02)
    z = rng.uniform(0.10, 0.39)
    sy = 1.0 if y > 0 else -1.0
    add_tube(
        bm, uv_layer,
        [(x, y, z), (x + rng.uniform(-0.05, 0.05), y + sy * rng.uniform(0.05, 0.10), z + rng.uniform(-0.03, 0.05))],
        [0.010, 0.002], segs=4, samples=2, mat_idx=rng.choice([0, 1]),
    )
'''


def build():
    build_asset(
        out_dir=HERE,
        name="hay_bale",
        materials=[
            {"name": "tp_hay_straw", "rgba": [0.86, 0.72, 0.30, 1.0], "roughness": 0.92, "tint": [0.92, 0.78, 0.34]},
            {"name": "tp_hay_dark",  "rgba": [0.74, 0.58, 0.22, 1.0], "roughness": 0.94, "tint": [0.80, 0.64, 0.26]},
            {"name": "tp_hay_twine", "rgba": [0.42, 0.30, 0.18, 1.0], "roughness": 0.90, "tint": [0.48, 0.34, 0.20]},
        ],
        donor_map={
            "tp_hay_straw": "wood_plank",
            "tp_hay_dark":  "wood_plank",
            "tp_hay_twine": "wood_dark",
        },
        size_units=105,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
