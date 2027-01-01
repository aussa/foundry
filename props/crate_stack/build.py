from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Batched stack of 3 wooden shipping crates (2 on bottom, 1 stacked on top) with corner framing
def add_crate(cx, cy, cz, s):
    add_box(bm, uv_layer, (s * 0.94, s * 0.94, s * 0.94), (cx, cy, cz + s * 0.5), mat_idx=0, uv_scale=1.6)
    # Corner frame posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            add_box(bm, uv_layer, (s * 0.10, s * 0.10, s), (cx + sx * s * 0.45, cy + sy * s * 0.45, cz + s * 0.5), mat_idx=1, uv_scale=2.0)

add_crate(-0.34,  0.00, 0.00, 0.62)
add_crate( 0.34,  0.04, 0.00, 0.58)
add_crate(-0.04, -0.02, 0.60, 0.54)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="crate_stack",
        materials=[
            {"name": "tp_cstack_plank", "rgba": [0.58, 0.40, 0.22, 1.0], "roughness": 0.82},
            {"name": "tp_cstack_frame", "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.86},
        ],
        donor_map={
            "tp_cstack_plank": "wood_plank",
            "tp_cstack_frame": "wood_dark",
        },
        size_units=130,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
