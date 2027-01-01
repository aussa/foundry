from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall-mounted striped cloth shop awning (2.20w x 1.15d): timber wall ledger, 2 forged iron diagonal support brackets,
# sloped alternating forest-green & cream striped fabric canopy, and scalloped front valance
# 1. Rear wall-mounted wooden ledger beam (y = 0.0, z = 0.62) & 2 iron support brackets
add_box(bm, uv_layer, (2.20, 0.09, 0.10), (0.0, 0.04, 0.62), mat_idx=0, uv_scale=2.0)
for sx in (-0.98, 0.98):
    add_tube(bm, uv_layer, [(sx, 0.02, 0.06), (sx, -0.96, 0.24)], 0.018, segs=6, samples=2, mat_idx=1)
    add_tube(bm, uv_layer, [(sx, 0.02, 0.62), (sx, -1.04, 0.22)], 0.020, segs=6, samples=2, mat_idx=1)

# 2. Sloped alternating green & cream striped cloth awning (7 stripes) + hanging front valance
ang = math.atan2(0.40, 1.08)
ca, sa = math.cos(ang), math.sin(ang)
n_st = 7
sw = 2.20 / n_st
for i in range(n_st):
    sx = -1.10 + (i + 0.5) * sw
    cmat = 2 if i % 2 == 0 else 3
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * (sw + 0.002) + sx
        py = v.co.y * 1.16
        pz = v.co.z * 0.020
        v.co = Vector((px, py * ca - pz * sa - 0.52, py * sa + pz * ca + 0.43))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = cmat
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.y * 2.0)
    add_box(bm, uv_layer, (sw - 0.01, 0.018, 0.20), (sx, -1.06, 0.13), mat_idx=cmat, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="awning",
        materials=[
            {"name": "tp_awn_wood",  "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_awn_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
            {"name": "tp_awn_green", "rgba": [0.18, 0.44, 0.24, 1.0], "roughness": 0.88, "tint": [0.22, 0.54, 0.30]},
            {"name": "tp_awn_cream", "rgba": [0.88, 0.82, 0.68, 1.0], "roughness": 0.88, "tint": [0.94, 0.88, 0.74]},
        ],
        donor_map={
            "tp_awn_wood":  "wood_dark",
            "tp_awn_iron":  "iron_forged",
            "tp_awn_green": "ceramic_cream",
            "tp_awn_cream": "ceramic_cream",
        },
        size_units=220,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
