from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Angled iron-lined wooden mine ore chute supported on sturdy timber trestle legs with raised side guard walls
ang = math.radians(-26.0)
ca, sa = math.cos(ang), math.sin(ang)

def add_chute_box(size, lx, ly, lz, mat_idx):
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * size[0] + lx
        py = v.co.y * size[1] + ly
        pz = v.co.z * size[2] + lz
        wy = py * ca - pz * sa
        wz = py * sa + pz * ca + 0.92
        v.co = Vector((px, wy, wz))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = mat_idx
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.y * 2.0)

# 1. Sloped open-top iron-lined trough floor + raised wooden/iron side walls (2.0 long)
add_chute_box((0.76, 2.00, 0.05), 0.0, 0.0, 0.0, 1)
for sx in (-0.38, 0.38):
    add_chute_box((0.055, 2.00, 0.24), sx, 0.0, 0.12, 0)
    add_chute_box((0.065, 2.00, 0.03), sx, 0.0, 0.24, 1)

# 2. Sturdy vertical timber trestle legs supporting the upper (-Y) and lower (+Y) ends of the chute
for sy, leg_h in ((-0.72, 1.24), (0.68, 0.62)):
    for sx in (-0.36, 0.36):
        add_box(bm, uv_layer, (0.09, 0.09, leg_h), (sx, sy, leg_h * 0.5), mat_idx=0, uv_scale=2.0)
    add_box(bm, uv_layer, (0.82, 0.08, 0.08), (0.0, sy, leg_h * 0.45), mat_idx=0, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="ore_chute",
        materials=[
            {"name": "tp_och_wood", "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.82},
            {"name": "tp_och_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_och_wood": "wood_dark",
            "tp_och_iron": "iron_forged",
        },
        size_units=205,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
