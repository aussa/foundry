#!/usr/bin/env python3
"""Build Twilight Princess log pile (stacked bark-covered timber logs with cut end-grain & side stakes)."""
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

rng = random.Random(31)

def add_log(cx, cy, cz, radius, length, yaw, bark_mat=0):
    segs = 10
    half_l = length * 0.5
    cyaw, syaw = math.cos(yaw), math.sin(yaw)
    r_front, r_back = [], []
    for i in range(segs):
        ang = (i / segs) * 2.0 * math.pi
        r = radius * (1.0 + 0.06 * math.sin(ang * 3.0 + cx * 5.0))
        lx, lz = r * math.cos(ang), r * math.sin(ang)
        for ly, target in [(-half_l, r_front), (half_l, r_back)]:
            wx = cx + lx * cyaw - ly * syaw
            wy = cy + lx * syaw + ly * cyaw
            target.append(bm.verts.new((wx, wy, cz + lz)))
    for i in range(segs):
        inext = (i + 1) % segs
        bm.faces.new((r_front[i], r_front[inext], r_back[inext], r_back[i])).material_index = bark_mat
    c_f = bm.verts.new((cx + half_l * syaw, cy - half_l * cyaw, cz))
    c_b = bm.verts.new((cx - half_l * syaw, cy + half_l * cyaw, cz))
    for i in range(segs):
        inext = (i + 1) % segs
        bm.faces.new((c_f, r_front[inext], r_front[i])).material_index = 2
        bm.faces.new((c_b, r_back[i], r_back[inext])).material_index = 2

r_base = 0.115
idx = 0
for count, z in [(4, 0.115), (3, 0.305), (2, 0.495), (1, 0.680)]:
    spacing = 0.235
    x0 = -0.5 * (count - 1) * spacing
    for i in range(count):
        cx = x0 + i * spacing + rng.uniform(-0.008, 0.008)
        cy = rng.uniform(-0.04, 0.04)
        add_log(cx, cy, z, r_base * rng.uniform(0.92, 1.04), rng.uniform(1.12, 1.28), rng.uniform(-0.035, 0.035), bark_mat=idx % 2)
        idx += 1

for sx in (-0.51, 0.51):
    for sy in (-0.32, 0.32):
        add_tube(bm, uv_layer, [(sx, sy, 0.0), (sx * 1.04, sy, 0.56)], [0.028, 0.022], segs=7, samples=4, mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
min_z = min(v.co.z for v in bm.verts)
if min_z < 0:
    for v in bm.verts:
        v.co.z -= min_z
'''

def build():
    build_asset(
        out_dir=HERE,
        name="log_pile",
        materials=[
            {"name": "tp_log_bark", "rgba": [0.40, 0.28, 0.18, 1.0], "roughness": 0.90, "tint": [0.40, 0.28, 0.18]},
            {"name": "tp_log_bark_alt", "rgba": [0.32, 0.23, 0.15, 1.0], "roughness": 0.92, "tint": [0.32, 0.23, 0.15]},
            {"name": "tp_log_end", "rgba": [0.80, 0.66, 0.44, 1.0], "roughness": 0.78, "tint": [0.80, 0.66, 0.44]},
        ],
        donor_map={
            "tp_log_bark": "wood_dark",
            "tp_log_bark_alt": "wood_dark",
            "tp_log_end": "wood_plank",
        },
        size_units=130,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
