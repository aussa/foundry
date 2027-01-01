from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ordon Ranch style tall galvanized metal dairy milk can (0.58m tall):
# cylindrical body with rolled base rim, tapered shoulder, cylindrical neck, mushroom domed lid, and 2 curved side carrying handles
body_prof = [
    (0.002, 0.00), (0.155, 0.00), (0.160, 0.025), (0.152, 0.035),
    (0.152, 0.34), (0.105, 0.42), (0.095, 0.50), (0.108, 0.515),
    (0.106, 0.55), (0.075, 0.575), (0.002, 0.585),
]
add_lathe(bm, uv_layer, body_prof, segs=18, mat_idx=0)
# 2 curved side carrying handles on the tapered shoulder (±X)
for sx in (-1.0, 1.0):
    h_pts = [(sx * 0.145, 0.0, 0.34), (sx * 0.195, 0.0, 0.38), (sx * 0.190, 0.0, 0.43), (sx * 0.105, 0.0, 0.44)]
    add_tube(bm, uv_layer, h_pts, 0.010, segs=6, samples=8, mat_idx=1)
# Lid handle arch on top
add_tube(bm, uv_layer, [(-0.04, 0.0, 0.575), (-0.03, 0.0, 0.615), (0.03, 0.0, 0.615), (0.04, 0.0, 0.575)], 0.008, segs=6, samples=6, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="milk_can",
        materials=[
            {"name": "tp_mcan_steel", "rgba": [0.64, 0.66, 0.70, 1.0], "roughness": 0.30, "metallic": 0.90, "tint": [0.84, 0.86, 0.90]},
            {"name": "tp_mcan_iron",  "rgba": [0.30, 0.32, 0.35, 1.0], "roughness": 0.42, "metallic": 0.88},
        ],
        donor_map={
            "tp_mcan_steel": "iron_forged",
            "tp_mcan_iron":  "iron_forged",
        },
        size_units=62,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
