#!/usr/bin/env python3
"""Build Twilight Princess bombable cracked masonry wall (deep jagged diagonal fissures carved directly into the stone)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import bmesh

# Bombable secret dungeon wall (2.0m x 2.0m x 0.36m) with a dramatic jagged diagonal X-crack CARVED into the stone!
# Built from a deep dark recessed inner core + 4 large fractured stone quadrants separated by real jagged diagonal fissures
add_box(bm, uv_layer, (1.96, 0.22, 1.96), (0.0, 0.0, 1.00), mat_idx=2)

def add_extruded_poly(pts_xz, y_front=-0.18, y_back=0.18, mat_idx=0):
    vf = [bm.verts.new((x, y_front, z)) for x, z in pts_xz]
    vb = [bm.verts.new((x, y_back,  z)) for x, z in pts_xz]
    # Front & back faces with planar UVs
    ff = bm.faces.new(vf)
    ff.material_index = mat_idx
    for lp in ff.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 0.9, lp.vert.co.z * 0.9)
    fb = bm.faces.new(list(reversed(vb)))
    fb.material_index = mat_idx
    for lp in fb.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 0.9, lp.vert.co.z * 0.9)
    # Side walls (exposed dark cracked bevel edges)
    n = len(pts_xz)
    for i in range(n):
        inext = (i + 1) % n
        fs = bm.faces.new((vf[i], vb[i], vb[inext], vf[inext]))
        fs.material_index = 1
        for lp in fs.loops:
            lp[uv_layer].uv = (lp.vert.co.y * 2.0, lp.vert.co.z * 0.9)

# 4 fractured stone slabs meeting around a jagged carved X-fissure centered at (0.0, 1.0)
# Top wedge slab
add_extruded_poly([
    (-0.98, 2.00), (0.98, 2.00), (0.68, 1.72), (0.34, 1.46),
    (0.02, 1.07), (-0.32, 1.42), (-0.64, 1.74),
], mat_idx=0)
# Bottom wedge slab
add_extruded_poly([
    (-0.98, 0.00), (-0.56, 0.28), (-0.26, 0.62), (0.00, 0.93),
    (0.28, 0.60), (0.60, 0.26), (0.98, 0.00),
], mat_idx=0)
# Left fractured slab
add_extruded_poly([
    (-0.98, 0.04), (-0.98, 1.96), (-0.68, 1.70), (-0.38, 1.38),
    (-0.07, 1.00), (-0.34, 0.64), (-0.62, 0.30),
], mat_idx=1)
# Right fractured slab
add_extruded_poly([
    (0.98, 1.96), (0.98, 0.04), (0.64, 0.30), (0.36, 0.64),
    (0.07, 1.00), (0.40, 1.42), (0.72, 1.68),
], mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="cracked_wall_bombable",
        materials=[
            {"name": "tp_cwall_stone", "rgba": [0.48, 0.46, 0.43, 1.0], "roughness": 0.90, "tint": [0.48, 0.46, 0.43]},
            {"name": "tp_cwall_alt",   "rgba": [0.41, 0.40, 0.38, 1.0], "roughness": 0.92, "tint": [0.41, 0.40, 0.38]},
            {"name": "tp_cwall_crack", "rgba": [0.08, 0.08, 0.09, 1.0], "roughness": 0.96, "tint": [0.08, 0.08, 0.09]},
        ],
        donor_map={
            "tp_cwall_stone": "stone_dark",
            "tp_cwall_alt":   "stone_dark",
            "tp_cwall_crack": "stone_dark",
        },
        size_units=205,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
