#!/usr/bin/env python3
"""Build Twilight Princess dungeon treasure pile (tumbled gold coins, bars, tilted goblets, tilted crown & angled Rupees)."""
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
from mathutils import Vector, Matrix

rng = random.Random(88)

def transform_new_verts(prev_count, center, rx, ry, rz):
    c = Vector(center)
    m = Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X')
    bm.verts.ensure_lookup_table()
    for v in bm.verts[prev_count:]:
        v.co = c + (m @ (v.co - c))

# 1. Organic gold base mound (1.12m wide x 0.36m tall)
segs = 18
levels = [(0.00, 0.54), (0.07, 0.48), (0.16, 0.38), (0.26, 0.24), (0.34, 0.10), (0.37, 0.02)]
rings = []
for il, (z, r_base) in enumerate(levels):
    rings.append([
        bm.verts.new((r_base * (1.0 + 0.08 * math.sin(2 * math.pi * j / segs * 3.0 + il)) * math.cos(2 * math.pi * j / segs),
                      r_base * (1.0 + 0.08 * math.sin(2 * math.pi * j / segs * 3.0 + il)) * math.sin(2 * math.pi * j / segs), z))
        for j in range(segs)
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=3.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0, flip=False)

# 2. 60 individual 3D gold coins tumbled at randomized 3D tilt/roll angles across the mound slope
for i in range(60):
    a = rng.uniform(0, 2.0 * math.pi)
    t = rng.uniform(0.08, 1.05)
    r = 0.56 * t
    cx, cy = r * math.cos(a), r * math.sin(a)
    z = max(0.010, 0.36 * max(0.0, 1.0 - t * 0.96) ** 1.15)
    h = 0.011 * rng.choice([1, 1, 1, 2])
    n0 = len(bm.verts)
    add_lathe(bm, uv_layer, [(0.032, z), (0.032, z + h)], segs=8, center=(cx, cy, 0.0), mat_idx=0 if i % 3 else 1)
    # Randomize pitch/roll to follow the slope naturally
    transform_new_verts(n0, (cx, cy, z), rng.uniform(-0.55, 0.55), rng.uniform(-0.55, 0.55), rng.uniform(0, 3.14))

# 3. Four tumbled gold bullion bars at varied 3D tilts
for bx, by, bz, rx, ry, rz in [
    (-0.28, -0.24, 0.12, 0.25, -0.18, 0.35),
    (-0.20, -0.28, 0.11, -0.15, 0.28, 0.90),
    ( 0.30, -0.20, 0.11, 0.30, 0.22, -0.45),
    (-0.26,  0.22, 0.13, -0.28, -0.20, 1.25),
]:
    n0 = len(bm.verts)
    add_box(bm, uv_layer, (0.14, 0.065, 0.048), (bx, by, bz), mat_idx=1, bevel=0.008)
    transform_new_verts(n0, (bx, by, bz), rx, ry, rz)

# 4. Two hollow ornate golden chalices partially buried & tilted into the mound slopes
for gx, gy, gz, rx, ry, rz in [
    (-0.20, 0.14, 0.14, 0.85, -0.50, 0.40),
    ( 0.24, 0.10, 0.10, -0.95, 0.60, -0.80),
]:
    n0 = len(bm.verts)
    add_lathe(bm, uv_layer, [(0.052, gz), (0.020, gz + 0.04), (0.020, gz + 0.10)], segs=10, center=(gx, gy, 0.0), mat_idx=1)
    add_hollow_lathe(bm, uv_layer, [(0.022, gz + 0.10), (0.068, gz + 0.15), (0.072, gz + 0.23)], wall_thickness=0.010, floor_z=gz + 0.115, segs=12, center=(gx, gy, 0.0), mat_idx=1)
    transform_new_verts(n0, (gx, gy, gz + 0.08), rx, ry, rz)

# 5. Jeweled golden royal crown nestled & partially buried into the top of the treasure heap
n0 = len(bm.verts)
crown_pts = [(0.115 * math.cos(2 * math.pi * j / 14), 0.115 * math.sin(2 * math.pi * j / 14), 0.315) for j in range(15)]
add_tube(bm, uv_layer, crown_pts, (0.032, 0.012), segs=6, samples=14, mat_idx=1)
for k in range(6):
    a = (k / 6.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.115 * ca, 0.115 * sa, 0.335), (0.125 * ca, 0.125 * sa, 0.415)], [0.020, 0.004], segs=5, samples=2, mat_idx=1)
    add_sphere(bm, uv_layer, (0.122 * ca, 0.122 * sa, 0.325), 0.014, segs=6, rings=4, mat_idx=3 if k % 2 == 0 else 4)
transform_new_verts(n0, (0.0, 0.0, 0.315), 0.42, -0.30, 0.50)

# 6. Ten faceted emerald, ruby & sapphire Rupees tumbled at random angles across the pile
gem_specs = [
    ( 0.06, -0.22, 0.26, 2), (-0.12, -0.06, 0.32, 3), ( 0.22, -0.08, 0.24, 4),
    (-0.32,  0.04, 0.18, 2), ( 0.02,  0.26, 0.22, 3), (-0.06, -0.38, 0.10, 4),
    ( 0.36,  0.02, 0.12, 2), (-0.22,  0.32, 0.12, 4), ( 0.14,  0.32, 0.14, 2), (0.02, -0.02, 0.40, 3),
]
for gx, gy, gz, gmat in gem_specs:
    n0 = len(bm.verts)
    add_lathe(bm, uv_layer, [(0.002, gz - 0.028), (0.030, gz), (0.030, gz + 0.036), (0.002, gz + 0.064)], segs=6, center=(gx, gy, 0.0), mat_idx=gmat)
    transform_new_verts(n0, (gx, gy, gz + 0.018), rng.uniform(-0.9, 0.9), rng.uniform(-0.9, 0.9), rng.uniform(0, 3.14))

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="treasure_pile",
        materials=[
            {"name": "tp_trsr_gold",  "rgba": [0.92, 0.74, 0.22, 1.0], "roughness": 0.26, "metallic": 0.92, "tint": [0.92, 0.74, 0.22]},
            {"name": "tp_trsr_cup",   "rgba": [0.96, 0.80, 0.30, 1.0], "roughness": 0.22, "metallic": 0.94, "tint": [0.96, 0.80, 0.30]},
            {"name": "tp_trsr_green", "rgba": [0.16, 0.82, 0.34, 1.0], "roughness": 0.18, "tint": [0.16, 0.82, 0.34]},
            {"name": "tp_trsr_red",   "rgba": [0.88, 0.18, 0.22, 1.0], "roughness": 0.18, "tint": [0.88, 0.18, 0.22]},
            {"name": "tp_trsr_blue",  "rgba": [0.18, 0.46, 0.92, 1.0], "roughness": 0.18, "tint": [0.18, 0.46, 0.92]},
        ],
        donor_map={
            "tp_trsr_gold":  "gold_ornate",
            "tp_trsr_cup":   "gold_ornate",
            "tp_trsr_green": "glass_smooth",
            "tp_trsr_red":   "glass_smooth",
            "tp_trsr_blue":  "glass_smooth",
        },
        size_units=120,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
