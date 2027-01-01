#!/usr/bin/env python3
"""Build Twilight Princess slotted floor circular saw-blade trap (stone track slot, toothed steel disc & brass hub)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Slotted stone floor track (1.80m long X) with a giant toothed steel circular saw blade rising out of the slot!
# 1. Twin stone floor slabs separated by a dark recessed blade slot along X
add_box(bm, uv_layer, (1.80, 0.30, 0.08), (0.0, -0.19, 0.04), mat_idx=0, bevel=0.010)
add_box(bm, uv_layer, (1.80, 0.30, 0.08), (0.0,  0.19, 0.04), mat_idx=0, bevel=0.010)
add_box(bm, uv_layer, (1.76, 0.08, 0.03), (0.0,  0.00, 0.015), mat_idx=1)  # dark slot floor
# Iron end bumpers
for sx in (-0.88, 0.88):
    add_box(bm, uv_layer, (0.08, 0.68, 0.10), (sx, 0.0, 0.05), mat_idx=1, bevel=0.008)

# 2. Giant toothed steel circular saw disc (radius 0.44m, centered at z = 0.08 in the XZ plane)
n_teeth = 20
r_inner = 0.37
r_outer = 0.45
cy_f, cy_b = -0.012, 0.012
cz = 0.08
ring_f, ring_b = [], []
for i in range(n_teeth * 2):
    a = (i / (n_teeth * 2)) * 2.0 * math.pi
    r = r_outer if i % 2 == 0 else r_inner
    # Only keep upper half + slightly below floor so it sits cleanly in the slot
    x = r * math.cos(a)
    z = max(0.02, cz + r * math.sin(a))
    ring_f.append(bm.verts.new((x, cy_f, z)))
    ring_b.append(bm.verts.new((x, cy_b, z)))

for i in range(len(ring_f)):
    inext = (i + 1) % len(ring_f)
    bm.faces.new((ring_f[i], ring_f[inext], ring_b[inext], ring_b[i])).material_index = 2
cf = bm.verts.new((0.0, cy_f, cz))
cb = bm.verts.new((0.0, cy_b, cz))
for i in range(len(ring_f)):
    inext = (i + 1) % len(ring_f)
    bm.faces.new((cf, ring_f[inext], ring_f[i])).material_index = 2
    bm.faces.new((cb, ring_b[i], ring_b[inext])).material_index = 2

# Central brass/iron axle hub
add_tube(bm, uv_layer, [(0.0, -0.04, cz), (0.0, 0.04, cz)], 0.095, segs=12, samples=2, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="saw_blade_trap",
        materials=[
            {"name": "tp_sawt_stone", "rgba": [0.46, 0.45, 0.43, 1.0], "roughness": 0.90, "tint": [0.46, 0.45, 0.43]},
            {"name": "tp_sawt_iron",  "rgba": [0.22, 0.23, 0.26, 1.0], "roughness": 0.48, "metallic": 0.85, "tint": [0.22, 0.23, 0.26]},
            {"name": "tp_sawt_steel", "rgba": [0.68, 0.70, 0.74, 1.0], "roughness": 0.26, "metallic": 0.92, "tint": [0.68, 0.70, 0.74]},
            {"name": "tp_sawt_brass", "rgba": [0.80, 0.62, 0.24, 1.0], "roughness": 0.34, "metallic": 0.86, "tint": [0.80, 0.62, 0.24]},
        ],
        donor_map={
            "tp_sawt_stone": "stone_dark",
            "tp_sawt_iron":  "iron_forged",
            "tp_sawt_steel": "iron_forged",
            "tp_sawt_brass": "gold_ornate",
        },
        size_units=185,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
