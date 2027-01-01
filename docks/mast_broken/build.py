#!/usr/bin/env python3
"""Build Twilight Princess detailed splintered shipwreck mast (deck collar, natural snapped top, yardarm, tattered sail & rigging)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# 1. Heavy timber deck-partner base collar + iron bolts at z = 0..0.14
add_lathe(bm, uv_layer, [(0.26, 0.00), (0.25, 0.08), (0.20, 0.14), (0.165, 0.15)], segs=12, mat_idx=0)
for i in range(6):
    a = (i / 6.0) * 2.0 * math.pi
    add_sphere(bm, uv_layer, (0.22 * math.cos(a), 0.22 * math.sin(a), 0.095), 0.014, segs=6, rings=3, mat_idx=2)

# 2. Main weathered timber mast trunk with an angled jagged snapped top (no unnatural spike crown)
segs = 14
trunk_levels = [
    (0.00, 0.165, 0.00,  0.00),
    (0.55, 0.155, 0.02, -0.01),
    (1.15, 0.142, 0.05, -0.03),
    (1.70, 0.130, 0.08, -0.04),
]
rings = []
for z, r, ox, oy in trunk_levels:
    rings.append([bm.verts.new((ox + r * math.cos(2 * math.pi * j / segs), oy + r * math.sin(2 * math.pi * j / segs), z)) for j in range(segs)])

# Jagged diagonal fracture ring at top of mast (sloping from z = 1.82 on -X to z = 2.18 on +X)
top_ring = []
for j in range(segs):
    a = (j / segs) * 2.0 * math.pi
    r = 0.125
    jag = 0.16 * math.cos(a) + 0.055 * math.sin(a * 3.0) + 0.035 * math.cos(a * 5.0)
    z = 1.98 + jag
    top_ring.append(bm.verts.new((0.09 + r * math.cos(a), -0.05 + r * math.sin(a), z)))
rings.append(top_ring)

connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
# Exposed pale splintered wood fracture cap
top_c = bm.verts.new((0.09, -0.05, 1.96))
for j in range(segs):
    jn = (j + 1) % segs
    bm.faces.new((top_ring[j], top_ring[jn], top_c)).material_index = 1

# 3. Three riveted forged-iron mast hoops
for mz, mr in [(0.42, 0.162), (1.08, 0.148), (1.58, 0.136)]:
    ox, oy = 0.09 * (mz / 1.88), -0.05 * (mz / 1.88)
    add_lathe(bm, uv_layer, [(mr, mz - 0.032), (mr, mz + 0.032)], segs=14, center=(ox, oy, 0.0), mat_idx=2, cap_bot=False, cap_top=False)

# 4. Broken angled cross-yardarm lashed to the mast at z = 1.48 with rope + tattered sail cloth hanging down
add_tube(bm, uv_layer, [(-0.72, -0.18, 1.62), (0.07, -0.18, 1.48), (0.64, -0.18, 1.32)], [0.036, 0.056, 0.038], segs=9, samples=6, mat_idx=0)
# Rope lashing binding yardarm to mast
for k in range(3):
    rz = 1.44 + k * 0.035
    add_tube(bm, uv_layer, [(-0.08, -0.22, rz), (0.08, -0.25, rz), (0.22, -0.04, rz), (0.07, 0.10, rz), (-0.08, -0.22, rz)], 0.015, segs=6, samples=12, mat_idx=3)

# Tattered cream canvas sail remnant draped from the broken yardarm
nx, nz = 8, 6
sail_grid = []
for iz in range(nz + 1):
    tz = iz / nz
    row = []
    for ix in range(nx + 1):
        tx = ix / nx
        x = -0.58 + tx * 1.05
        hem_len = 0.72 - 0.28 * math.sin(tx * math.pi * 2.5) - 0.18 * tx
        z_top = 1.58 - tx * 0.24
        z = z_top - tz * hem_len
        y = -0.20 - 0.06 * math.sin(tz * math.pi) + 0.03 * math.sin(tx * 6.0)
        row.append(bm.verts.new((x, y, z)))
    sail_grid.append(row)
for iz in range(nz):
    for ix in range(nx):
        bm.faces.new((sail_grid[iz][ix], sail_grid[iz][ix+1], sail_grid[iz+1][ix+1], sail_grid[iz+1][ix])).material_index = 4

# 5. Dangling broken rope shrouds resting on the deck
add_tube(bm, uv_layer, [(0.20, -0.04, 1.58), (0.36, -0.06, 1.02), (0.46, -0.10, 0.42), (0.50, -0.16, 0.02)], 0.015, segs=6, samples=10, mat_idx=3)
add_tube(bm, uv_layer, [(-0.08, -0.04, 1.58), (-0.28, 0.06, 0.96), (-0.38, 0.14, 0.36), (-0.34, 0.22, 0.02)], 0.014, segs=6, samples=10, mat_idx=3)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="mast_broken",
        materials=[
            {"name": "tp_mast_wood",   "rgba": [0.38, 0.28, 0.19, 1.0], "roughness": 0.90, "tint": [0.38, 0.28, 0.19]},
            {"name": "tp_mast_split",  "rgba": [0.72, 0.58, 0.38, 1.0], "roughness": 0.85, "tint": [0.72, 0.58, 0.38]},
            {"name": "tp_mast_iron",   "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.48, "metallic": 0.84, "tint": [0.26, 0.27, 0.30]},
            {"name": "tp_mast_rope",   "rgba": [0.64, 0.52, 0.32, 1.0], "roughness": 0.88, "tint": [0.64, 0.52, 0.32]},
            {"name": "tp_mast_canvas", "rgba": [0.80, 0.74, 0.62, 1.0], "roughness": 0.90, "tint": [0.80, 0.74, 0.62]},
        ],
        donor_map={
            "tp_mast_wood":   "wood_dark",
            "tp_mast_split":  "wood_plank",
            "tp_mast_iron":   "iron_forged",
            "tp_mast_rope":   "wood_plank",
            "tp_mast_canvas": "ceramic_cream",
        },
        size_units=235,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
