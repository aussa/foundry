from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Modular sloped tiled roof section (2.0w x 1.6d sloped at 30 deg): timber rafters & roof deck underneath,
# 6 overlapping courses of curved terracotta/slate roof tiles on top, and a ridge cap beam
ang = math.radians(30.0)
ca, sa = math.cos(ang), math.sin(ang)

def add_sloped_box(size, lx, ly, lz, mat_idx):
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * size[0] + lx
        py = v.co.y * size[1] + ly
        pz = v.co.z * size[2] + lz
        wy = py * ca - pz * sa
        wz = py * sa + pz * ca + 0.46
        v.co = Vector((px, wy, wz))
    faces = list({f for v in verts for f in v.link_faces})
    for f in faces:
        f.material_index = mat_idx
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 1.5, loop.vert.co.y * 1.5)

# 1. 4 timber rafters & roof sheathing deck underneath
for sx in (-0.88, -0.30, 0.30, 0.88):
    add_sloped_box((0.10, 1.64, 0.12), sx, 0.0, -0.06, 0)
add_sloped_box((2.00, 1.60, 0.04), 0.0, 0.0, 0.02, 0)

# 2. 6 overlapping courses of scalloped terracotta roof tiles (each course stepped slightly above the one below)
for row in range(6):
    ly = -0.66 + row * 0.26
    lz = 0.065 + (row % 2) * 0.004
    # Main tile course slab
    add_sloped_box((2.00, 0.29, 0.036), 0.0, ly, lz, 1)
    # 8 raised half-round barrel tile ridges per course
    for col in range(8):
        lx = -0.875 + col * 0.25
        add_sloped_box((0.065, 0.29, 0.034), lx, ly, lz + 0.024, 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="roof_tile_section",
        materials=[
            {"name": "tp_roof_wood",  "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.82},
            {"name": "tp_roof_tile",  "rgba": [0.56, 0.26, 0.18, 1.0], "roughness": 0.84, "tint": [0.72, 0.36, 0.24]},
            {"name": "tp_roof_ridge", "rgba": [0.48, 0.22, 0.15, 1.0], "roughness": 0.86, "tint": [0.62, 0.30, 0.20]},
        ],
        donor_map={
            "tp_roof_wood":  "wood_dark",
            "tp_roof_tile":  "stone_dark",
            "tp_roof_ridge": "stone_dark",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
