from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Large tied burlap grain sack with slumped heavy belly, cinched rope neck, and flared ruffled ears
PROFILE = [
    (0.180, 0.000, 0), (0.245, 0.045, 0), (0.270, 0.160, 0), (0.255, 0.310, 0),
    (0.205, 0.450, 0), (0.125, 0.545, 0), (0.088, 0.585, 1), (0.092, 0.612, 1),
    (0.088, 0.630, 0), (0.145, 0.700, 0), (0.115, 0.730, 0), (0.032, 0.680, 0),
]
SEGS = 18
rings = []
for r, z, _ in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        fold = 1.0 + (0.10 * math.cos(5 * a) if z > 0.56 else 0.04 * math.sin(3 * a))
        ring.append(bm.verts.new((r * 1.12 * fold * math.cos(a), r * 0.90 * fold * math.sin(a), z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="sack_grain",
        materials=[
            {"name": "tp_sgrain_burlap", "rgba": [0.70, 0.58, 0.42, 1.0], "roughness": 0.90, "tint": [0.78, 0.66, 0.48], "wrap": "mirror"},
            {"name": "tp_sgrain_rope",   "rgba": [0.46, 0.34, 0.18, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_sgrain_burlap": "ceramic_cream",
            "tp_sgrain_rope":   "wood_dark",
        },
        size_units=73,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
