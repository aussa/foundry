from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Sculpted papery garlic bulb with 8 distinct clove lobes, tapered top stalk, and root hairs at base
PROFILE = [
    (0.012, 0.012, 0), (0.028, 0.017, 0), (0.040, 0.030, 0), (0.042, 0.048, 0),
    (0.034, 0.066, 0), (0.016, 0.080, 0), (0.008, 0.096, 0), (0.006, 0.118, 1), (0.003, 0.126, 1),
]
SEGS = 24
rings = []
for r, z, _ in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        lobe_amp = 0.12 if 0.022 <= z <= 0.070 else 0.02
        lobe = 1.0 + lobe_amp * abs(math.cos(4 * a))
        ring.append(bm.verts.new((r * lobe * math.cos(a), r * lobe * math.sin(a), z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1)

# Tuft of 9 delicate root hairs at the bottom
for i in range(9):
    a = 2 * math.pi * i / 9.0 + 0.15
    dx, dy = math.cos(a), math.sin(a)
    r0 = 0.005 + (i % 2) * 0.004
    pts = sample_curve([
        (dx * r0, dy * r0, 0.013),
        (dx * (r0 + 0.007), dy * (r0 + 0.007), 0.006),
        (dx * (r0 + 0.014), dy * (r0 + 0.014), 0.000),
    ], 4)
    side = Vector((-dy, dx, 0.0))
    hr = []
    for j, p in enumerate(pts):
        tang = (pts[1] - pts[0] if j == 0 else (pts[-1] - pts[-2] if j == len(pts) - 1 else pts[j + 1] - pts[j - 1])).normalized()
        nrm = tang.cross(side).normalized()
        rad = 0.0012 * (1.0 - 0.5 * j / 3.0)
        hr.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 4) + side * math.sin(2 * math.pi * k / 4)) * rad) for k in range(4)])
    connect_rings(bm, uv_layer, hr, 1)
    cap_ring(bm, uv_layer, hr[0], 1, flip=True)
    cap_ring(bm, uv_layer, hr[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="garlic",
        materials=[
            {"name": "tp_garlic_skin", "rgba": [0.92, 0.88, 0.82, 1.0], "roughness": 0.65},
            {"name": "tp_garlic_stem", "rgba": [0.56, 0.48, 0.36, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_garlic_skin": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_garlic_stem": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=12,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
