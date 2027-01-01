from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Curved 45-degree iron minecart track segment (center radius = 2.0m, gauge = 0.62m) with 6 radial timber sleeper ties & 2 smooth curved iron rails
r_mid = 2.00
# 6 radial timber sleeper ties spanning angle -22.5 deg to +22.5 deg
for i in range(6):
    a = math.radians(-20.0 + i * 8.0)
    ca, sa = math.cos(a), math.sin(a)
    cx = (ca * r_mid) - r_mid
    cy = sa * r_mid
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px, py, pz = v.co.x * 0.96, v.co.y * 0.13, v.co.z * 0.055
        v.co = Vector((px * ca - py * sa + cx, px * sa + py * ca + cy, pz + 0.0275))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = 0
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.y * 2.0)

# 2 smooth curved forged iron rails at r = r_mid ± 0.31, resting on top of the ties (z = 0.085)
for dr in (-0.31, 0.31):
    rr = r_mid + dr
    pts = [((math.cos(math.radians(-22.5 + 45.0 * i / 12.0)) * rr) - r_mid,
             math.sin(math.radians(-22.5 + 45.0 * i / 12.0)) * rr, 0.085) for i in range(13)]
    add_tube(bm, uv_layer, pts, (0.030, 0.020), segs=6, samples=13, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rail_curve",
        materials=[
            {"name": "tp_rcrv_wood", "rgba": [0.36, 0.23, 0.13, 1.0], "roughness": 0.84},
            {"name": "tp_rcrv_iron", "rgba": [0.28, 0.29, 0.32, 1.0], "roughness": 0.42, "metallic": 0.88},
        ],
        donor_map={
            "tp_rcrv_wood": "wood_dark",
            "tp_rcrv_iron": "iron_forged",
        },
        size_units=190,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
