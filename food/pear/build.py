from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
PROFILE = [
    (0.004, 0.002), (0.024, 0.000), (0.048, 0.014), (0.062, 0.044),
    (0.060, 0.078), (0.044, 0.112), (0.032, 0.146), (0.026, 0.172),
    (0.016, 0.186), (0.004, 0.188),
]
SEGS = 20
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z in PROFILE
]
connect_rings(bm, uv_layer, rings, 0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

stem_pts = sample_curve([(0.0, 0.0, 0.184), (0.002, 0.0, 0.204), (0.008, 0.003, 0.220)], 5)
side = Vector((0.0, 1.0, 0.0))
s_rings = []
for i, p in enumerate(stem_pts):
    tang = (stem_pts[1] - stem_pts[0] if i == 0 else (stem_pts[-1] - stem_pts[-2] if i == len(stem_pts) - 1 else stem_pts[i + 1] - stem_pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    r = 0.0045 if i < len(stem_pts) - 1 else 0.003
    s_rings.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 6) + side * math.sin(2 * math.pi * k / 6)) * r) for k in range(6)])
connect_rings(bm, uv_layer, s_rings, 1)
cap_ring(bm, uv_layer, s_rings[-1], 1)

add_card(bm, uv_layer, (0.005, 0.0, 0.202), (0.032, 0.016, 0.214), (0.056, 0.0, 0.208), (0.032, -0.016, 0.214), 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pear",
        materials=[
            {"name": "tp_pear_skin", "rgba": [0.48, 0.66, 0.20, 1.0], "roughness": 0.48},
            {"name": "tp_pear_stem", "rgba": [0.36, 0.24, 0.14, 1.0], "roughness": 0.85},
            {"name": "tp_pear_leaf", "rgba": [0.25, 0.50, 0.20, 1.0], "roughness": 0.70},
        ],
        donor_map={
            "tp_pear_skin": ["/res/Stage/D_MN05A/R50_00.arc", "model.bmd", "Q_Moss_LT"],
            "tp_pear_stem": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_pear_leaf": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_Leaf"],
        },
        size_units=20,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
