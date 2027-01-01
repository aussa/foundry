#!/usr/bin/env python3
"""Build Twilight Princess felled log camp seat (half-split timber bench with bark underside & notched cradle legs)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Flat-topped hewn felled log bench (1.45m long X, seat height 0.42m)
# 1. Half-cylinder split log resting at z = 0.22..0.42 (flat hewn top at z = 0.42, curved bark underside)
segs_arc = 10
half_l = 0.72
r_log = 0.19
r_left, r_right = [], []
for i in range(segs_arc + 1):
    # Sweep bottom semicircle from pi to 2*pi
    a = math.pi + (i / segs_arc) * math.pi
    py = r_log * math.cos(a)
    pz = 0.36 + r_log * math.sin(a)
    r_left.append(bm.verts.new((-half_l, py, pz)))
    r_right.append(bm.verts.new(( half_l, py, pz)))

# Bark underside faces with UVs
for i in range(segs_arc):
    f = bm.faces.new((r_left[i], r_right[i], r_right[i+1], r_left[i+1]))
    f.material_index = 0
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 1.5, (i / segs_arc) * 2.0)
# Flat hewn top plank face with proper planar wood-grain UVs
f_top = bm.faces.new((r_left[0], r_left[-1], r_right[-1], r_right[0]))
f_top.material_index = 1
for lp in f_top.loops:
    lp[uv_layer].uv = (lp.vert.co.x * 1.4, lp.vert.co.y * 2.2)
# End-grain caps with proper planar UVs
for cap_verts in (list(reversed(r_left)), r_right):
    fc = bm.faces.new(cap_verts)
    fc.material_index = 1
    for lp in fc.loops:
        lp[uv_layer].uv = (lp.vert.co.y * 2.5, lp.vert.co.z * 2.5)

# 2. Two sturdy short log cradle legs supporting the bench at x = ±0.48
for sx in (-0.48, 0.48):
    add_tube(bm, uv_layer, [(sx, -0.22, 0.11), (sx, 0.22, 0.11)], 0.11, segs=10, samples=2, mat_idx=0)
    # Flat bottom contact pads
    add_box(bm, uv_layer, (0.18, 0.40, 0.04), (sx, 0.0, 0.02), mat_idx=0)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="log_seat",
        materials=[
            {"name": "tp_lseat_bark", "rgba": [0.38, 0.27, 0.17, 1.0], "roughness": 0.90, "tint": [0.38, 0.27, 0.17]},
            {"name": "tp_lseat_hewn", "rgba": [0.74, 0.58, 0.38, 1.0], "roughness": 0.78, "tint": [0.74, 0.58, 0.38]},
        ],
        donor_map={
            "tp_lseat_bark": "wood_dark",
            "tp_lseat_hewn": "wood_plank",
        },
        size_units=150,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
