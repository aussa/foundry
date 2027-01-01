from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Roasted bone-in meat haunch lying on its side: plump roasted meat leg with protruding bone and knuckle
PROFILE = [
    (0.012, -0.140, 0), (0.048, -0.125, 0), (0.072, -0.080, 0), (0.078, -0.020, 0),
    (0.068,  0.040, 0), (0.046,  0.085, 0), (0.024,  0.105, 0),
    (0.014,  0.106, 1), (0.014,  0.165, 1), (0.024,  0.180, 1), (0.012,  0.192, 1),
]
SEGS = 16
rings = []
for r, x, _ in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        ring.append(bm.verts.new((x, r * math.cos(a), 0.078 + r * 0.90 * math.sin(a))))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="meat_haunch",
        materials=[
            {"name": "tp_haunch_meat", "rgba": [0.58, 0.26, 0.14, 1.0], "roughness": 0.45},
            {"name": "tp_haunch_bone", "rgba": [0.92, 0.88, 0.80, 1.0], "roughness": 0.65},
        ],
        donor_map={
            "tp_haunch_meat": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_haunch_bone": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=33,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
