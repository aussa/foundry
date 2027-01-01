from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Papery golden-brown bulb onion with tapered neck, subtle vertical ridges, and delicate root hairs at base
PROFILE = [
    (0.010, 0.014, 1), (0.024, 0.020, 0), (0.042, 0.036, 0), (0.049, 0.058, 0),
    (0.044, 0.082, 0), (0.026, 0.102, 0), (0.011, 0.118, 0), (0.008, 0.138, 1), (0.004, 0.150, 1),
]
SEGS = 18
rings = []
for r, z, _ in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        rib = 1.0 + 0.03 * math.cos(9 * a)
        ring.append(bm.verts.new((r * rib * math.cos(a), r * rib * math.sin(a), z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 1, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1)

# Tuft of 9 little root hairs sprouting downward and outward from the base
for i in range(9):
    a = 2 * math.pi * i / 9.0 + 0.2
    dx, dy = math.cos(a), math.sin(a)
    r0 = 0.004 + (i % 2) * 0.004
    pts = sample_curve([
        (dx * r0, dy * r0, 0.016),
        (dx * (r0 + 0.008), dy * (r0 + 0.008), 0.007),
        (dx * (r0 + 0.016), dy * (r0 + 0.016), 0.000),
    ], 4)
    side = Vector((-dy, dx, 0.0))
    hr = []
    for j, p in enumerate(pts):
        tang = (pts[1] - pts[0] if j == 0 else (pts[-1] - pts[-2] if j == len(pts) - 1 else pts[j + 1] - pts[j - 1])).normalized()
        nrm = tang.cross(side).normalized()
        rad = 0.0014 * (1.0 - 0.5 * j / 3.0)
        hr.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 4) + side * math.sin(2 * math.pi * k / 4)) * rad) for k in range(4)])
    connect_rings(bm, uv_layer, hr, 1)
    cap_ring(bm, uv_layer, hr[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="onion",
        materials=[
            {"name": "tp_onion_skin", "rgba": [0.78, 0.56, 0.28, 1.0], "roughness": 0.58},
            {"name": "tp_onion_stem", "rgba": [0.46, 0.34, 0.20, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_onion_skin": ["/res/Object/SnowSoup.arc", "y2ndsoup.bmd", "W_2ndSoup"],
            "tp_onion_stem": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=15,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
