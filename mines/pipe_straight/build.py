from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy riveted forged-iron steam/water pipe segment (2.0 long along X) with flanged bolted end collars & center reinforcement ring
cz = 0.19
# Main iron pipe barrel (r = 0.14, x = -1.0..+1.0)
add_tube(bm, uv_layer, [(-1.00, 0.0, cz), (1.00, 0.0, cz)], 0.14, segs=16, samples=2, mat_idx=0)
# Heavy flanged end collars (x = ±0.96) + center seam collar (x = 0.0)
for sx, r_col, w_col in ((-0.96, 0.19, 0.04), (0.0, 0.16, 0.05), (0.96, 0.19, 0.04)):
    add_tube(bm, uv_layer, [(sx - w_col, 0.0, cz), (sx + w_col, 0.0, cz)], r_col, segs=16, samples=2, mat_idx=1)
# 6 bolts around each end flange
for sx in (-0.96, 0.96):
    for i in range(6):
        a = 2.0 * math.pi * i / 6.0
        add_sphere(bm, uv_layer, (sx, math.cos(a) * 0.168, cz + math.sin(a) * 0.168), 0.015, segs=6, rings=4, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pipe_straight",
        materials=[
            {"name": "tp_pstr_iron",   "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_pstr_flange", "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.48, "metallic": 0.88, "tint": [0.76, 0.78, 0.82]},
        ],
        donor_map={
            "tp_pstr_iron":   "iron_forged",
            "tp_pstr_flange": "iron_forged",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
