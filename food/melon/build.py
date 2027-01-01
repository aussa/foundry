from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Whole ribbed watermelon / cantaloupe resting on its side along X with short curly vine stem
PROFILE = [
    (0.010, -0.155), (0.052, -0.146), (0.095, -0.118), (0.122, -0.072),
    (0.132,  0.000), (0.122,  0.072), (0.095,  0.118), (0.052,  0.146), (0.010,  0.155),
]
SEGS = 22
rings = []
for r, x in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        rib = 1.0 + 0.028 * math.cos(11 * a)
        ring.append(bm.verts.new((x, r * rib * math.cos(a), 0.132 + r * rib * math.sin(a))))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Short curly stem at +X end
st_pts = sample_curve([(0.152, 0.0, 0.132), (0.172, 0.006, 0.140), (0.184, 0.014, 0.132)], 5)
up = Vector((0.0, 0.0, 1.0))
s_rings = []
for i, p in enumerate(st_pts):
    tang = (st_pts[1] - st_pts[0] if i == 0 else (st_pts[-1] - st_pts[-2] if i == len(st_pts) - 1 else st_pts[i + 1] - st_pts[i - 1])).normalized()
    side = tang.cross(up).normalized()
    nrm = side.cross(tang).normalized()
    s_rings.append([bm.verts.new(p + (side * math.cos(2 * math.pi * k / 6) + nrm * math.sin(2 * math.pi * k / 6)) * 0.007) for k in range(6)])
connect_rings(bm, uv_layer, s_rings, 1)
cap_ring(bm, uv_layer, s_rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="melon",
        materials=[
            {"name": "tp_melon_rind", "rgba": [0.20, 0.46, 0.18, 1.0], "roughness": 0.48},
            {"name": "tp_melon_stem", "rgba": [0.38, 0.28, 0.14, 1.0], "roughness": 0.85},
        ],
        donor_map={
            "tp_melon_rind": ["/res/Stage/D_MN05A/R50_00.arc", "model.bmd", "Q_Moss_LT"],
            "tp_melon_stem": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=34,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
