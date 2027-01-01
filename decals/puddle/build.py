#!/usr/bin/env python3
"""Build Twilight Princess glossy flat rainwater puddle decal."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

segs = 22
ring_t, ring_b = [], []
for j in range(segs):
    a = (j / segs) * 2.0 * math.pi
    r = 0.48 * (1.0 + 0.18 * math.sin(a * 3.0) + 0.10 * math.cos(a * 5.0))
    ring_t.append(bm.verts.new((r * math.cos(a), r * 0.78 * math.sin(a), 0.008)))
    ring_b.append(bm.verts.new((r * math.cos(a), r * 0.78 * math.sin(a), 0.000)))
tc, bc = bm.verts.new((0.0, 0.0, 0.008)), bm.verts.new((0.0, 0.0, 0.000))
for j in range(segs):
    jn = (j + 1) % segs
    bm.faces.new((tc, ring_t[j], ring_t[jn])).material_index = 0
    bm.faces.new((bc, ring_b[jn], ring_b[j])).material_index = 0
    bm.faces.new((ring_b[j], ring_b[jn], ring_t[jn], ring_t[j])).material_index = 0

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="puddle",
        materials=[
            {"name": "tp_pud_water", "rgba": [0.22, 0.38, 0.48, 1.0], "roughness": 0.08, "alpha": 0.65, "ior": 1.33, "tint": [0.22, 0.38, 0.48]},
        ],
        donor_map={"tp_pud_water": "glass_smooth"},
        size_units=115,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
