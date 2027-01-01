from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed rustic artisan sourdough loaf: full rounded dome, 4 deep diagonal baker's scores with lifted crust ears,
# and subtle hand-shaped organic irregularity.
SEGS = 28
PROFILE = [
    (0.088, 0.000, 0),
    (0.118, 0.008, 0),
    (0.135, 0.028, 0),
    (0.140, 0.054, 0),
    (0.134, 0.082, 0),
    (0.118, 0.106, 1),
    (0.094, 0.124, 1),
    (0.066, 0.136, 1),
    (0.036, 0.143, 1),
    (0.010, 0.146, 1),
]
rings = []
for ri, (r, z, _) in enumerate(PROFILE):
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        # Subtle organic hand-formed irregularity
        wobble = 1.0 + 0.025 * math.sin(3 * a + 0.6) + 0.015 * math.cos(5 * a - 0.4)
        x = r * 1.36 * wobble * math.cos(a)
        y = r * 0.84 * wobble * math.sin(a)
        dz = 0.0
        # 4 diagonal baker's scores with recessed groove + raised crust lip ("ear")
        if z > 0.075:
            fade = min(1.0, (z - 0.075) / 0.035)
            for sc in (-0.095, -0.032, 0.032, 0.095):
                u = (x - sc) * 0.84 + y * 0.54
                if abs(u) < 0.022:
                    # Deep groove at u=0, raised ear lip at u=+0.014
                    if u < 0.008:
                        dz -= 0.013 * fade * math.cos(math.pi * u / 0.032)
                    else:
                        dz += 0.006 * fade * math.sin(math.pi * (u - 0.008) / 0.014)
        ring.append(bm.verts.new((x, y, z + dz)))
    rings.append(ring)

connect_rings(
    bm, uv_layer, rings,
    mat_fn=lambda i: PROFILE[i][2],
    u_fn=2.0,
    v_fn=lambda i, m: (i / 9.0, (i + 1) / 9.0),
)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bread_loaf",
        materials=[
            {"name": "tp_bread_crust", "rgba": [0.64, 0.38, 0.16, 1.0], "roughness": 0.82},
            {"name": "tp_bread_top",   "rgba": [0.80, 0.58, 0.30, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_bread_crust": ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
            "tp_bread_top":   ["/res/Object/SnowSoup.arc", "y2ndsoup.bmd", "W_2ndSoup"],
        },
        size_units=34,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
