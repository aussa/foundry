from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Garden rake lying flat: long wooden shaft, forged iron Y-brace & crossbar head with 9 downward iron teeth
z_mid = 0.068
# Long wooden shaft along Y (-0.68 to +0.52)
add_tube(bm, uv_layer, [(0.0, -0.68, z_mid), (0.0, 0.52, z_mid)], 0.015, segs=8, samples=2, mat_idx=0)
# Iron socket & Y-braces connecting shaft to crossbar
add_tube(bm, uv_layer, [(0.0, 0.46, z_mid), (0.0, 0.56, z_mid)], 0.018, segs=8, samples=2, mat_idx=1)
for sx in (-0.11, 0.11):
    add_tube(bm, uv_layer, [(0.0, 0.48, z_mid), (sx, 0.56, z_mid)], 0.007, segs=5, samples=2, mat_idx=1)
# Iron crossbar head along X (-0.18 to +0.18)
add_box(bm, uv_layer, (0.38, 0.018, 0.018), (0.0, 0.56, z_mid), mat_idx=1, uv_scale=4.0)
# 9 evenly spaced downward iron teeth (z = z_mid down to 0.0)
for i in range(9):
    tx = -0.16 + i * 0.040
    add_tube(bm, uv_layer, [(tx, 0.56, z_mid), (tx, 0.56, 0.0)], [0.005, 0.0022], segs=5, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rake",
        materials=[
            {"name": "tp_rake_wood", "rgba": [0.48, 0.31, 0.16, 1.0], "roughness": 0.76},
            {"name": "tp_rake_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_rake_wood": "wood_plank",
            "tp_rake_iron": "iron_forged",
        },
        size_units=130,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
