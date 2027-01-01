from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed French baguette with classic deep diagonal slashes & raised crust ears along the top ridge
NX = 28
SEGS = 18
rings = []
for ix in range(NX + 1):
    tx = ix / NX
    x = -0.240 + 0.480 * tx
    # Tapered baguette profile
    r = 0.042 * (math.sin(math.pi * (0.04 + 0.92 * tx)) ** 0.42)
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        y = r * 1.15 * math.cos(a)
        z = 0.032 + r * 0.86 * math.sin(a)
        # 5 classic deep diagonal baguette cuts with raised crust lip ("ear")
        if z > 0.044:
            fade = min(1.0, (z - 0.044) / 0.016)
            for sc in (-0.155, -0.078, 0.000, 0.078, 0.155):
                u = (x - sc) * 0.72 + y * 0.69
                if abs(u) < 0.022:
                    if u < 0.006:
                        z -= 0.011 * fade * math.cos(math.pi * u / 0.032)
                    else:
                        z += 0.006 * fade * math.sin(math.pi * (u - 0.006) / 0.016)
        ring.append(bm.verts.new((x, y, max(0.0, z))))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bread_baguette",
        materials=[
            {"name": "tp_baguette_crust", "rgba": [0.74, 0.48, 0.22, 1.0], "roughness": 0.78},
        ],
        donor_map={
            "tp_baguette_crust": ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
        },
        size_units=48,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
