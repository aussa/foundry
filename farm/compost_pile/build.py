#!/usr/bin/env python3
"""Build Twilight Princess compost pile (organic dark-earth mound with straw, mulch, leaves & timber bin frame)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import random
import bmesh

rng = random.Random(73)

for px, py in [(-0.56, -0.46), (0.56, -0.46), (-0.56, 0.46), (0.56, 0.46)]:
    add_box(bm, uv_layer, (0.07, 0.07, 0.46), (px, py, 0.23), mat_idx=4)

for z in (0.09, 0.22, 0.35):
    add_box(bm, uv_layer, (1.16, 0.035, 0.105), (0.0, 0.46, z), mat_idx=4)
    add_box(bm, uv_layer, (0.035, 0.94, 0.105), (-0.56, 0.0, z), mat_idx=4)
    add_box(bm, uv_layer, (0.035, 0.94, 0.105), (0.56, 0.0, z), mat_idx=4)

rings = []
segs = 18
levels = [
    (0.00, 0.54, 0.46),
    (0.10, 0.52, 0.44),
    (0.22, 0.46, 0.39),
    (0.34, 0.37, 0.32),
    (0.45, 0.24, 0.21),
    (0.54, 0.11, 0.10),
]
for il, (z, rx, ry) in enumerate(levels):
    ring = []
    for j in range(segs):
        ang = (j / segs) * 2.0 * math.pi
        spill = 0.08 * max(0.0, -math.sin(ang)) * (1.0 - il / len(levels))
        n = 1.0 + 0.08 * math.sin(ang * 3.0 + il * 1.1) + 0.05 * math.cos(ang * 5.0 - il)
        x = min(0.53, max(-0.53, rx * n * math.cos(ang)))
        y = min(0.43, (ry * n + spill) * math.sin(ang))
        dz = 0.02 * math.sin(ang * 4.0 + il) if il > 0 else 0.0
        ring.append(bm.verts.new((x, y, max(0.0, z + dz))))
    rings.append(ring)

for i in range(len(rings) - 1):
    r0, r1 = rings[i], rings[i + 1]
    for j in range(segs):
        jn = (j + 1) % segs
        f = bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))
        f.material_index = 0 if (i + j) % 3 != 0 else 1

top_c = bm.verts.new((0.0, 0.02, 0.57))
bot_c = bm.verts.new((0.0, 0.0, 0.0))
for j in range(segs):
    jn = (j + 1) % segs
    bm.faces.new((rings[-1][j], rings[-1][jn], top_c)).material_index = 0
    bm.faces.new((bot_c, rings[0][jn], rings[0][j])).material_index = 0

for _ in range(18):
    a = rng.uniform(0, 2.0 * math.pi)
    t = rng.uniform(0.15, 0.85)
    r = 0.44 * (1.0 - t * 0.72)
    z = 0.52 * t + 0.04
    add_sphere(bm, uv_layer, (r * math.cos(a), r * math.sin(a), z), rng.uniform(0.03, 0.055), segs=6, rings=4, scale=(1.2, 0.9, 0.65), mat_idx=1)

for _ in range(16):
    a = rng.uniform(0, 2.0 * math.pi)
    t = rng.uniform(0.15, 0.90)
    r = 0.45 * (1.0 - t * 0.72)
    z = 0.52 * t + 0.05
    cx, cy = r * math.cos(a), r * math.sin(a)
    dx, dy = rng.uniform(-0.12, 0.12), rng.uniform(-0.12, 0.12)
    add_tube(bm, uv_layer, [(cx, cy, z), (cx + dx * 0.5, cy + dy * 0.5, z + 0.03), (cx + dx, cy + dy, z - 0.01)], 0.006, segs=4, samples=4, mat_idx=2)

for _ in range(12):
    a = rng.uniform(0, 2.0 * math.pi)
    t = rng.uniform(0.20, 0.88)
    r = 0.44 * (1.0 - t * 0.70)
    z = 0.53 * t + 0.04
    add_box(bm, uv_layer, (0.065, 0.045, 0.008), (r * math.cos(a), r * math.sin(a), z), rot_z=rng.uniform(0, 3.14), mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="compost_pile",
        materials=[
            {"name": "tp_compost_soil", "rgba": [0.28, 0.20, 0.14, 1.0], "roughness": 0.95, "tint": [0.28, 0.20, 0.14]},
            {"name": "tp_compost_mulch", "rgba": [0.42, 0.30, 0.18, 1.0], "roughness": 0.92, "tint": [0.42, 0.30, 0.18]},
            {"name": "tp_compost_straw", "rgba": [0.76, 0.62, 0.30, 1.0], "roughness": 0.88, "tint": [0.76, 0.62, 0.30]},
            {"name": "tp_compost_leaf", "rgba": [0.36, 0.44, 0.20, 1.0], "roughness": 0.85, "tint": [0.36, 0.44, 0.20]},
            {"name": "tp_compost_wood", "rgba": [0.46, 0.34, 0.22, 1.0], "roughness": 0.85, "tint": [0.46, 0.34, 0.22]},
        ],
        donor_map={
            "tp_compost_soil": "stone_dark",
            "tp_compost_mulch": "stone_dark",
            "tp_compost_straw": "wicker_woven",
            "tp_compost_leaf": "foliage_green",
            "tp_compost_wood": "wood_dark",
        },
        size_units=125,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
