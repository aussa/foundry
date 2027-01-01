from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall-mounted wooden shelf with beveled plank and twin carved corbel brackets underneath
add_box(bm, uv_layer, (0.960, 0.240, 0.036), (0.0, 0.0, 0.180), mat_idx=0, bevel=0.004, uv_scale=2.0)
for sx in (-0.34, 0.34):
    add_box(bm, uv_layer, (0.044, 0.180, 0.042), (sx, -0.02, 0.142), mat_idx=1, bevel=0.004, uv_scale=2.5)
    add_box(bm, uv_layer, (0.044, 0.044, 0.165), (sx,  0.09, 0.082), mat_idx=1, bevel=0.004, uv_scale=2.5)
    add_tube(bm, uv_layer, [(sx, 0.08, 0.025), (sx, -0.08, 0.155)], 0.018, segs=6, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="shelf_wall",
        materials=[
            {"name": "tp_swall_plank",   "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.78},
            {"name": "tp_swall_bracket", "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.84},
        ],
        donor_map={
            "tp_swall_plank":   "wood_plank",
            "tp_swall_bracket": "wood_dark",
        },
        size_units=96,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
