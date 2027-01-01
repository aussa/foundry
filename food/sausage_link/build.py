from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Chain of 3 tied rustic sausage links curving along X
def add_link(cx, cy, ang_z):
    ca, sa = math.cos(ang_z), math.sin(ang_z)
    xs = [-0.048, -0.042, -0.024, 0.000, 0.024, 0.042, 0.048]
    rs = [ 0.004,  0.014,  0.019, 0.020, 0.019, 0.014, 0.004]
    rings = []
    for lx, r in zip(xs, rs):
        ring = []
        for k in range(10):
            a = 2 * math.pi * k / 10
            ly = r * math.cos(a)
            lz = 0.020 + r * math.sin(a)
            wx = cx + lx * ca - ly * sa
            wy = cy + lx * sa + ly * ca
            ring.append(bm.verts.new((wx, wy, lz)))
        rings.append(ring)
    connect_rings(bm, uv_layer, rings, 0)
    cap_ring(bm, uv_layer, rings[0], 0, flip=True)
    cap_ring(bm, uv_layer, rings[-1], 0)

add_link(-0.092,  0.012,  0.22)
add_link( 0.000,  0.000, -0.10)
add_link( 0.092, -0.010,  0.20)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="sausage_link",
        materials=[
            {"name": "tp_sausage_skin", "rgba": [0.58, 0.24, 0.16, 1.0], "roughness": 0.44},
        ],
        donor_map={
            "tp_sausage_skin": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=28,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
