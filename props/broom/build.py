from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed straw sweeping broom: wooden handle, cinched binding collar, and 28 individual tapered straw bristle strands
import random
rng = random.Random(12)

add_tube(bm, uv_layer, [(0.0, 0.0, 0.260), (0.0, 0.0, 1.280)], 0.015, segs=8, samples=4, mat_idx=0)
# Cinched binding band around top of bristles
add_lathe(bm, uv_layer, [(0.036, 0.255), (0.042, 0.275), (0.032, 0.305)], segs=14, mat_fn=2)

# 56 dense individual tapered straw bristle strands fanning out in an oval fan down to the floor (z = 0.0)
for i in range(56):
    a = 2 * math.pi * i / 56.0 + rng.uniform(-0.06, 0.06)
    layer = 0.25 + 0.75 * (i % 4) / 3.0
    tx = 0.028 * layer * 1.2 * math.cos(a)
    ty = 0.028 * layer * 0.5 * math.sin(a)
    bx = 0.140 * layer * 1.25 * math.cos(a) + rng.uniform(-0.008, 0.008)
    by = 0.140 * layer * 0.48 * math.sin(a) + rng.uniform(-0.006, 0.006)
    mx = (tx + bx) * 0.5 + rng.uniform(-0.005, 0.005)
    my = (ty + by) * 0.5 + rng.uniform(-0.004, 0.004)
    add_tube(bm, uv_layer, [(tx, ty, 0.295), (mx, my, 0.150), (bx, by, 0.000)], [0.005, 0.0042, 0.0020], segs=4, samples=4, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="broom",
        materials=[
            {"name": "tp_broom_wood",  "rgba": [0.48, 0.30, 0.16, 1.0], "roughness": 0.80},
            {"name": "tp_broom_straw", "rgba": [0.80, 0.66, 0.32, 1.0], "roughness": 0.88},
            {"name": "tp_broom_bind",  "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_broom_wood":  "wood_dark",
            "tp_broom_straw": "cheese_yellow",
            "tp_broom_bind":  "wood_dark",
        },
        size_units=128,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
