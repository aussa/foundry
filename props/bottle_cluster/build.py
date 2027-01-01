from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Batched cluster of 5 varied glass tavern bottles (green, amber, and dark glass) with corks
specs = [
    (-0.075, -0.045, 0.036, 0.28, 0),
    ( 0.015, -0.060, 0.040, 0.32, 1),
    ( 0.085, -0.010, 0.034, 0.25, 0),
    (-0.035,  0.055, 0.042, 0.30, 1),
    ( 0.055,  0.065, 0.035, 0.27, 0),
]
for bx, by, br, bh, bmat in specs:
    prof = [(br * 0.9, 0.0, bmat), (br, bh * 0.04, bmat), (br, bh * 0.58, bmat), (br * 0.38, bh * 0.74, bmat), (br * 0.38, bh * 0.92, bmat), (br * 0.34, bh * 0.94, 2), (br * 0.32, bh, 2)]
    rings = [[bm.verts.new((bx + r * math.cos(2 * math.pi * k / 12), by + r * math.sin(2 * math.pi * k / 12), z)) for k in range(12)] for r, z, _ in prof]
    connect_rings(bm, uv_layer, rings, mat_fn=lambda i: prof[i][2])
    cap_ring(bm, uv_layer, rings[0], bmat, flip=True)
    cap_ring(bm, uv_layer, rings[-1], 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bottle_cluster",
        materials=[
            {"name": "tp_bclus_green", "rgba": [0.16, 0.34, 0.18, 1.0], "roughness": 0.10, "alpha": 0.55, "ior": 1.50},
            {"name": "tp_bclus_amber", "rgba": [0.64, 0.36, 0.12, 1.0], "roughness": 0.12, "alpha": 0.58, "ior": 1.50, "tint": [0.76, 0.42, 0.14]},
            {"name": "tp_bclus_cork",  "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_bclus_green": "moss_green",
            "tp_bclus_amber": "ceramic_cream",
            "tp_bclus_cork":  "wood_dark",
        },
        size_units=32,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
