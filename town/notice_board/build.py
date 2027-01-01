from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Roofed town bulletin notice board (1.40w x 2.05h): 2 sturdy timber posts with base braces,
# framed wooden bulletin board with 4 pinned parchment notices of varied sizes/tilts, and a pitched shingled wooden roof
# 1. 2 sturdy vertical timber posts (x = ±0.58, z = 0..1.85) + base feet
for sx in (-0.58, 0.58):
    add_box(bm, uv_layer, (0.10, 0.10, 1.85), (sx, 0.0, 0.925), mat_idx=0, uv_scale=1.8)
    add_box(bm, uv_layer, (0.14, 0.38, 0.08), (sx, 0.0, 0.04), mat_idx=0, bevel=0.008, uv_scale=2.0)

# 2. Framed bulletin board panel (z = 0.88..1.66)
add_box(bm, uv_layer, (1.12, 0.055, 0.78), (0.0, 0.0, 1.27), mat_idx=1, uv_scale=2.0)
for sz in (0.88, 1.66):
    add_box(bm, uv_layer, (1.24, 0.09, 0.07), (0.0, 0.0, sz), mat_idx=0, uv_scale=2.0)

# 3. 4 pinned parchment notices on the front (-Y = -0.032) with iron tacks
notes = [
    (-0.34, 1.40, 0.22, 0.28,  4.0),
    (-0.04, 1.34, 0.24, 0.32, -3.5),
    ( 0.28, 1.42, 0.20, 0.24,  6.0),
    ( 0.24, 1.10, 0.26, 0.20, -2.5),
]
for nx, nz, nw, nh, ydeg in notes:
    r = math.radians(ydeg)
    cr, sr = math.cos(r), math.sin(r)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        ux, uz = v.co.x * nw, v.co.z * nh
        v.co = Vector((ux * cr - uz * sr + nx, v.co.y * 0.006 - 0.032, ux * sr + uz * cr + nz))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = 2
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.z * 3.0)
    add_sphere(bm, uv_layer, (nx, -0.037, nz + nh * 0.40), 0.010, segs=6, rings=4, mat_idx=3)

# 4. Pitched shingled wooden roof overhanging the board (z = 1.78..2.06)
for side in (-1.0, 1.0):
    ang = math.radians(side * 28.0)
    ca, sa = math.cos(ang), math.sin(ang)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * 1.48
        py = v.co.y * 0.44
        pz = v.co.z * 0.055
        v.co = Vector((px, py * ca - pz * sa + side * 0.18, py * sa + pz * ca + 1.92))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = 0
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.y * 2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="notice_board",
        materials=[
            {"name": "tp_nbrd_dark",  "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_nbrd_board", "rgba": [0.50, 0.34, 0.19, 1.0], "roughness": 0.82},
            {"name": "tp_nbrd_paper", "rgba": [0.88, 0.81, 0.66, 1.0], "roughness": 0.86, "tint": [0.94, 0.88, 0.74]},
            {"name": "tp_nbrd_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_nbrd_dark":  "wood_dark",
            "tp_nbrd_board": "wood_plank",
            "tp_nbrd_paper": "ceramic_cream",
            "tp_nbrd_iron":  "iron_forged",
        },
        size_units=208,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
