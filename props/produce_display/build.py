from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Open wooden market crate filled with 26 mixed fruits settled with rectangular-crate gravity & wall collision
import random
from mathutils import Euler
rng = random.Random(77)

# Open wooden market crate (inner bounds: x in [-0.24, 0.24], y in [-0.16, 0.16], floor z = 0.020)
add_box(bm, uv_layer, (0.520, 0.360, 0.020), (0.0, 0.0, 0.010), mat_idx=0, uv_scale=2.0)
for sy in (-0.170, 0.170):
    add_box(bm, uv_layer, (0.520, 0.020, 0.180), (0.0, sy, 0.100), mat_idx=0, uv_scale=2.0)
for sx in (-0.250, 0.250):
    add_box(bm, uv_layer, (0.020, 0.360, 0.180), (sx, 0.0, 0.100), mat_idx=0, uv_scale=2.0)

# Spawn 26 fruits and settle them with 80 iterations of gravity + sphere-sphere + rectangular crate wall collisions!
fruits = []
for i in range(26):
    r = rng.uniform(0.042, 0.052)
    x = rng.uniform(-0.18, 0.18)
    y = rng.uniform(-0.10, 0.10)
    z = 0.065 + (i // 9) * 0.090 + rng.uniform(0.0, 0.015)
    fruits.append([Vector((x, y, z)), r])

for _ in range(80):
    for f in fruits:
        f[0].z -= 0.004
    for i in range(len(fruits)):
        pi, ri = fruits[i]
        for j in range(i + 1, len(fruits)):
            pj, rj = fruits[j]
            dvec = pj - pi
            dist = dvec.length
            min_d = (ri + rj) * 0.96
            if 1e-6 < dist < min_d:
                push = dvec * ((min_d - dist) / (2.0 * dist))
                pi -= push
                pj += push
    for p, r in fruits:
        if p.z < 0.020 + r:
            p.z = 0.020 + r
        p.x = max(-0.240 + r, min(0.240 - r, p.x))
        p.y = max(-0.160 + r, min(0.160 - r, p.y))

for i, (p, r) in enumerate(fruits):
    rot = Euler((rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28)), "XYZ").to_matrix()
    add_sphere(bm, uv_layer, p, r, segs=8, rings=5, rot=rot, mat_idx=1 + (i % 3))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="produce_display",
        materials=[
            {"name": "tp_pdisp_crate",  "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.84},
            {"name": "tp_pdisp_red",    "rgba": [0.78, 0.16, 0.14, 1.0], "roughness": 0.44},
            {"name": "tp_pdisp_orange", "rgba": [0.92, 0.48, 0.10, 1.0], "roughness": 0.52},
            {"name": "tp_pdisp_green",  "rgba": [0.44, 0.64, 0.20, 1.0], "roughness": 0.48},
        ],
        donor_map={
            "tp_pdisp_crate":  "wood_plank",
            "tp_pdisp_red":    "berry_red",
            "tp_pdisp_orange": "crust_golden",
            "tp_pdisp_green":  "moss_green",
        },
        size_units=54,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
