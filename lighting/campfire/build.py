from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wilderness campfire: ring of 12 irregular mossy stones, dark ash/ember bed, and 5 teepee-stacked firewood logs
import random
from mathutils import Euler
rng = random.Random(88)

# Ring of 12 organic rounded stones around r = 0.44m
for i in range(12):
    a = 2 * math.pi * i / 12.0 + rng.uniform(-0.08, 0.08)
    r = 0.44 + rng.uniform(-0.03, 0.03)
    rot = Euler((rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2), a), "XYZ").to_matrix()
    add_sphere(bm, uv_layer, (r * math.cos(a), r * math.sin(a), 0.075), rng.uniform(0.095, 0.125), segs=8, rings=5, scale=(1.1, 0.85, 0.68), rot=rot, mat_idx=0)

# Glowing ash & ember mound in the center
add_lathe(bm, uv_layer, [(0.36, 0.000), (0.30, 0.045), (0.14, 0.085), (0.01, 0.095)], segs=14, mat_fn=2)

# 5 firewood logs stacked in a classic teepee leaning together at the center
for i in range(5):
    a = 2 * math.pi * i / 5.0 + 0.3
    bx, by = 0.32 * math.cos(a), 0.32 * math.sin(a)
    tx, ty = -0.05 * math.cos(a), -0.05 * math.sin(a)
    add_tube(bm, uv_layer, [(bx, by, 0.045), (tx, ty, 0.360)], 0.042, segs=7, samples=3, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="campfire",
        materials=[
            {"name": "tp_cfire_stone",  "rgba": [0.46, 0.45, 0.42, 1.0], "roughness": 0.88},
            {"name": "tp_cfire_log",    "rgba": [0.38, 0.22, 0.12, 1.0], "roughness": 0.88},
            {"name": "tp_cfire_embers", "rgba": [0.86, 0.28, 0.08, 1.0], "roughness": 0.82, "tint": [0.96, 0.32, 0.08]},
        ],
        donor_map={
            "tp_cfire_stone":  "stone_dark",
            "tp_cfire_log":    "wood_dark",
            "tp_cfire_embers": "crust_golden",
        },
        size_units=112,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
