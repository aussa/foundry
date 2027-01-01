from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rustic organic lumpy potato resting on its side
PROFILE = [
    (0.006, -0.068), (0.022, -0.062), (0.036, -0.042), (0.044, -0.015),
    (0.046,  0.012), (0.040,  0.040), (0.026,  0.060), (0.008,  0.068),
]
SEGS = 16
rings = []
for ri, (r, x) in enumerate(PROFILE):
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        lump = 1.0 + 0.08 * math.sin(2 * a + ri * 0.7) + 0.05 * math.cos(3 * a - ri * 0.5)
        y = r * lump * math.cos(a)
        z = 0.040 + r * 0.82 * lump * math.sin(a)
        ring.append(bm.verts.new((x, y, z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="potato",
        materials=[
            {"name": "tp_potato_skin", "rgba": [0.76, 0.60, 0.30, 1.0], "roughness": 0.86},
        ],
        donor_map={
            "tp_potato_skin": ["/res/Object/SnowSoup.arc", "y2ndsoup.bmd", "W_2ndSoup"],
        },
        size_units=14,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
