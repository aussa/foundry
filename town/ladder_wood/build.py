from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Climbable wooden ladder (2.40m tall x 0.48m wide): 2 sturdy beveled wooden side rails & 8 round wooden rungs
for sx in (-0.21, 0.21):
    add_box(bm, uv_layer, (0.048, 0.068, 2.40), (sx, 0.0, 1.20), mat_idx=0, bevel=0.005, uv_scale=1.8)
for i in range(8):
    rz = 0.22 + i * 0.28
    add_tube(bm, uv_layer, [(-0.21, 0.0, rz), (0.21, 0.0, rz)], 0.018, segs=8, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="ladder_wood",
        materials=[
            {"name": "tp_lad_rail", "rgba": [0.42, 0.27, 0.15, 1.0], "roughness": 0.80},
            {"name": "tp_lad_rung", "rgba": [0.50, 0.34, 0.19, 1.0], "roughness": 0.78},
        ],
        donor_map={
            "tp_lad_rail": "wood_dark",
            "tp_lad_rung": "wood_plank",
        },
        size_units=240,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
