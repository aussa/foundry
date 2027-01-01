from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Spoked cast-iron steam pipe valve wheel: flanged valve bonnet housing, threaded stem, and 5-spoked crimson handwheel
# 1. Flanged iron valve bonnet base & threaded brass stem (z = 0..0.18)
add_lathe(bm, uv_layer, [(0.002, 0.0), (0.075, 0.0), (0.075, 0.024), (0.048, 0.036), (0.042, 0.095), (0.002, 0.095)], segs=12, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.090), (0.0, 0.0, 0.195)], 0.016, segs=10, samples=2, mat_idx=1)

# 2. 5-spoked cast-iron crimson handwheel at z = 0.185 (r = 0.16)
zw = 0.185
rim_pts = [(math.cos(2 * math.pi * i / 20) * 0.16, math.sin(2 * math.pi * i / 20) * 0.16, zw) for i in range(21)]
add_tube(bm, uv_layer, rim_pts, 0.016, segs=8, samples=20, mat_idx=2, cap_start=False, cap_end=False)
add_lathe(bm, uv_layer, [(0.002, zw - 0.018), (0.032, zw - 0.018), (0.032, zw + 0.018), (0.002, zw + 0.018)], segs=10, mat_idx=2)
for i in range(5):
    a = 2.0 * math.pi * i / 5.0
    add_tube(bm, uv_layer, [(0.0, 0.0, zw), (math.cos(a) * 0.155, math.sin(a) * 0.155, zw)], 0.010, segs=6, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="valve_wheel",
        materials=[
            {"name": "tp_valv_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_valv_brass", "rgba": [0.78, 0.60, 0.24, 1.0], "roughness": 0.32, "metallic": 0.88},
            {"name": "tp_valv_red",   "rgba": [0.58, 0.14, 0.12, 1.0], "roughness": 0.48, "metallic": 0.65, "tint": [0.76, 0.20, 0.18]},
        ],
        donor_map={
            "tp_valv_iron":  "iron_forged",
            "tp_valv_brass": "gold_band",
            "tp_valv_red":   "iron_forged",
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
