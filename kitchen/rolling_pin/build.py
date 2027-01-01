from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Turned wooden baker's rolling pin lying along X with tapered end handles
PROF = [
    (0.008, -0.210), (0.016, -0.200), (0.017, -0.155), (0.012, -0.135),
    (0.030, -0.128), (0.032, -0.118), (0.032,  0.118), (0.030,  0.128),
    (0.012,  0.135), (0.017,  0.155), (0.016,  0.200), (0.008,  0.210),
]
rings = [
    [bm.verts.new((x, r * math.cos(2 * math.pi * k / 16), 0.032 + r * math.sin(2 * math.pi * k / 16))) for k in range(16)]
    for r, x in PROF
]
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rolling_pin",
        materials=[
            {"name": "tp_rpin_wood", "rgba": [0.64, 0.46, 0.26, 1.0], "roughness": 0.72, "wrap": "mirror"},
        ],
        donor_map={"tp_rpin_wood": "wood_plank"},
        size_units=42,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
