from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Toothed cast-brass/iron mechanical cogwheel lying flat (0.36m diameter): 12 radial gear teeth, recessed web, central hub & hollow axle bore
# 1. Outer rim ring (hollow cylinder from r=0.11 to 0.145, z=0..0.055)
add_hollow_lathe(bm, uv_layer, [(0.145, 0.0), (0.145, 0.055)], wall_thickness=0.032, floor_z=0.0, segs=24, mat_idx=0, open_bottom=True)
# Recessed inner web plate (z=0.015..0.040)
add_hollow_lathe(bm, uv_layer, [(0.115, 0.015), (0.115, 0.040)], wall_thickness=0.065, floor_z=0.0, segs=20, mat_idx=1, open_bottom=True)
# Central raised axle hub with open center bore (r=0.024..0.055, z=0..0.070)
add_hollow_lathe(bm, uv_layer, [(0.055, 0.0), (0.055, 0.070)], wall_thickness=0.030, floor_z=0.0, segs=16, mat_idx=0, open_bottom=True)

# 2. 12 projecting trapezoidal gear teeth around the perimeter
for i in range(12):
    a = 2.0 * math.pi * i / 12.0
    ca, sa = math.cos(a), math.sin(a)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * 0.038 + 0.160
        py = v.co.y * 0.028
        pz = v.co.z * 0.050 + 0.0275
        v.co = Vector((px * ca - py * sa, px * sa + py * ca, pz))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = 0
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 4.0, loop.vert.co.y * 4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="gear_small",
        materials=[
            {"name": "tp_gsmt_brass", "rgba": [0.74, 0.56, 0.22, 1.0], "roughness": 0.34, "metallic": 0.88},
            {"name": "tp_gsmt_iron",  "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_gsmt_brass": "gold_band",
            "tp_gsmt_iron":  "iron_forged",
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
