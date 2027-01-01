from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cluster of plump purple grapes tapering to a point, with woody vine stem and grape leaf
def add_grape(cx, cy, cz, r=0.015):
    prof = [(r * 0.3, -r), (r * 0.9, -r * 0.55), (r, 0.0), (r * 0.9, r * 0.55), (r * 0.3, r)]
    rings = [
        [bm.verts.new((cx + rad * math.cos(2 * math.pi * k / 8), cy + rad * math.sin(2 * math.pi * k / 8), cz + dz)) for k in range(8)]
        for rad, dz in prof
    ]
    connect_rings(bm, uv_layer, rings, 0)
    cap_ring(bm, uv_layer, rings[0], 0, flip=True)
    cap_ring(bm, uv_layer, rings[-1], 0)

# Layered conical cluster (resting slightly on its side/base)
layers = [
    (0.016, 1, 0.000, 0.015),
    (0.036, 4, 0.015, 0.015),
    (0.060, 6, 0.024, 0.016),
    (0.086, 7, 0.030, 0.016),
    (0.112, 6, 0.026, 0.015),
    (0.132, 4, 0.016, 0.014),
]
for li, (z, count, ring_r, gr) in enumerate(layers):
    for k in range(count):
        a = 2 * math.pi * k / count + li * 0.45
        add_grape(ring_r * math.cos(a), ring_r * math.sin(a), z, gr)

# Woody vine stem at top
stem_pts = sample_curve([(0.0, 0.0, 0.132), (0.004, 0.002, 0.160), (0.018, 0.006, 0.180)], 5)
side = Vector((0.0, 1.0, 0.0))
s_rings = []
for i, p in enumerate(stem_pts):
    tang = (stem_pts[1] - stem_pts[0] if i == 0 else (stem_pts[-1] - stem_pts[-2] if i == len(stem_pts) - 1 else stem_pts[i + 1] - stem_pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    s_rings.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 6) + side * math.sin(2 * math.pi * k / 6)) * 0.004) for k in range(6)])
connect_rings(bm, uv_layer, s_rings, 1)
cap_ring(bm, uv_layer, s_rings[-1], 1)

# Grape leaf
add_card(bm, uv_layer, (0.006, 0.0, 0.158), (0.038, 0.022, 0.170), (0.068, 0.0, 0.154), (0.038, -0.022, 0.170), 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="grapes",
        materials=[
            {"name": "tp_grape_berry", "rgba": [0.34, 0.14, 0.42, 1.0], "roughness": 0.36},
            {"name": "tp_grape_stem",  "rgba": [0.36, 0.24, 0.14, 1.0], "roughness": 0.85},
            {"name": "tp_grape_leaf",  "rgba": [0.22, 0.48, 0.18, 1.0], "roughness": 0.70},
        ],
        donor_map={
            "tp_grape_berry": ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_grape_stem":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_grape_leaf":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_Leaf"],
        },
        size_units=18,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
