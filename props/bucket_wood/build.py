from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Iron-banded wooden bucket: genuinely empty/hollow all the way to the bottom,
# with tapered staves, twin iron hoops, side lugs, and arched iron bail handle.
PROFILE = [
    (0.112, 0.000, 0),
    (0.118, 0.045, 1), (0.123, 0.048, 1), (0.125, 0.078, 1), (0.121, 0.081, 0),
    (0.132, 0.195, 1), (0.137, 0.198, 1), (0.139, 0.228, 1), (0.135, 0.231, 0),
    (0.142, 0.278, 0),
    (0.132, 0.278, 0),
    (0.126, 0.230, 0),
    (0.114, 0.080, 0),
    (0.104, 0.022, 0),
]
SEGS = 18
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z, _ in PROFILE
]
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Two iron lugs on +X and -X rim
for sx in (1.0, -1.0):
    add_box(bm, uv_layer, (0.018, 0.026, 0.042), (sx * 0.142, 0.0, 0.278), mat_idx=1, bevel=0.002, uv_scale=3.0)

# Arched iron bail handle spanning from -X lug over the top to +X lug
h_pts = []
for i in range(13):
    a = math.pi * i / 12.0
    h_pts.append(Vector((-0.144 * math.cos(a), 0.0, 0.285 + 0.155 * math.sin(a))))
side = Vector((0.0, 1.0, 0.0))
h_rings = []
for i, p in enumerate(h_pts):
    tang = (h_pts[1] - h_pts[0] if i == 0 else (h_pts[-1] - h_pts[-2] if i == len(h_pts) - 1 else h_pts[i + 1] - h_pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    r = 0.0055 if 4 <= i <= 8 else 0.0042
    h_rings.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 6) + side * math.sin(2 * math.pi * k / 6)) * r) for k in range(6)])
connect_rings(bm, uv_layer, h_rings, 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bucket_wood",
        materials=[
            {"name": "tp_bucket_wood", "rgba": [0.48, 0.30, 0.16, 1.0], "roughness": 0.80},
            {"name": "tp_bucket_iron", "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
        ],
        donor_map={
            "tp_bucket_wood": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_bucket_iron": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
        },
        size_units=44,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
