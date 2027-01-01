from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Massive Goron Mines / Water Temple spoked gear wheel (1.60m diameter, standing vertical in XZ plane):
# heavy outer iron rim, 16 big gear teeth, 6 heavy spoked arms, and central bronze-collared axle hub
cz = 0.82
# 1. Outer circular iron gear rim (in XZ plane, r = 0.68)
rim_pts = [(math.cos(2 * math.pi * i / 28) * 0.68, 0.0, cz + math.sin(2 * math.pi * i / 28) * 0.68) for i in range(29)]
add_tube(bm, uv_layer, rim_pts, (0.065, 0.085), segs=8, samples=28, mat_idx=0, cap_start=False, cap_end=False)

# 2. 16 heavy forged gear teeth projecting radially around the rim
for i in range(16):
    a = 2.0 * math.pi * i / 16.0
    ca, sa = math.cos(a), math.sin(a)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * 0.13 + 0.76
        pz = v.co.z * 0.10
        py = v.co.y * 0.14
        v.co = Vector((px * ca - pz * sa, py, px * sa + pz * ca + cz))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = 0
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.z * 2.0)

# 3. 6 heavy spokes + central bronze-collared axle hub
add_tube(bm, uv_layer, [(0.0, -0.11, cz), (0.0, 0.11, cz)], 0.17, segs=14, samples=2, mat_idx=1)
for i in range(6):
    a = 2.0 * math.pi * i / 6.0
    add_tube(bm, uv_layer, [(0.0, 0.0, cz), (math.cos(a) * 0.66, 0.0, cz + math.sin(a) * 0.66)], (0.042, 0.055), segs=6, samples=2, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="gear_large",
        materials=[
            {"name": "tp_glrg_iron",  "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_glrg_brass", "rgba": [0.74, 0.56, 0.22, 1.0], "roughness": 0.34, "metallic": 0.88},
        ],
        donor_map={
            "tp_glrg_iron":  "iron_forged",
            "tp_glrg_brass": "gold_band",
        },
        size_units=165,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
