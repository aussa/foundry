from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Hollow woven firewood basket with 7 split logs resting naturally on the floor and leaning against the basket rim
import random
rng = random.Random(31)

add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.175, 0.000), (0.205, 0.065), (0.232, 0.210), (0.245, 0.310), (0.252, 0.326)],
    wall_thickness=0.016, floor_z=0.025, segs=20, mat_fn=0, u_fn=3.0,
)

# Each log's base sits on the floor (z=0.026) on one side of the basket and leans across so its upper body
# rests directly against the opposite inner rim (r_rim_in = 0.236 at z=0.326)!
for i in range(7):
    a = 2 * math.pi * i / 7.0 + rng.uniform(-0.2, 0.2)
    r_log = rng.uniform(0.034, 0.044)
    # Bottom sits near center/opposite side on the floor
    bx = -0.095 * math.cos(a) + rng.uniform(-0.02, 0.02)
    by = -0.095 * math.sin(a) + rng.uniform(-0.02, 0.02)
    bz = 0.026 + r_log * 0.5
    # Contact point resting right against the inner rim (r = 0.236 - r_log) at z = 0.326
    rx = (0.236 - r_log) * math.cos(a)
    ry = (0.236 - r_log) * math.sin(a)
    rz = 0.326
    # Extend log 0.10m past the rim contact point along its natural lean direction
    d = (Vector((rx, ry, rz)) - Vector((bx, by, bz))).normalized()
    top = Vector((rx, ry, rz)) + d * rng.uniform(0.08, 0.14)
    add_tube(bm, uv_layer, [(bx, by, bz), (top.x, top.y, top.z)], r_log, segs=7, samples=3, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="firewood_basket",
        materials=[
            {"name": "tp_fwbasket_wicker", "rgba": [0.64, 0.46, 0.24, 1.0], "roughness": 0.84},
            {"name": "tp_fwbasket_log",    "rgba": [0.40, 0.24, 0.12, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_fwbasket_wicker": "wood_plank",
            "tp_fwbasket_log":    "wood_dark",
        },
        size_units=52,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
