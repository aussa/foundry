from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Low upholstered wooden footrest with 4 turned legs and plush tufted cushion top
for sx in (-0.175, 0.175):
    for sy in (-0.120, 0.120):
        add_tube(bm, uv_layer, [(sx, sy, 0.000), (sx, sy, 0.165)], [0.016, 0.024], segs=8, samples=3, mat_idx=0)
add_box(bm, uv_layer, (0.420, 0.310, 0.048), (0.0, 0.0, 0.180), mat_idx=0, bevel=0.005, uv_scale=2.5)
add_box(bm, uv_layer, (0.400, 0.290, 0.072), (0.0, 0.0, 0.236), mat_idx=1, bevel=0.022, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="footstool",
        materials=[
            {"name": "tp_fstool_wood",    "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_fstool_cushion", "rgba": [0.62, 0.16, 0.16, 1.0], "roughness": 0.88, "tint": [0.70, 0.18, 0.18]},
        ],
        donor_map={
            "tp_fstool_wood":    "wood_dark",
            "tp_fstool_cushion": "ceramic_cream",
        },
        size_units=42,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
