from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Iron-banded merchant lockbox / cashbox: dark oak strongbox with forged iron straps, corner brackets, front lock hasp, and top iron carry handle
# Main wooden box body (z=0..0.13) + slightly overhanging lid (z=0.13..0.165)
add_box(bm, uv_layer, (0.300, 0.190, 0.130), (0.0, 0.0, 0.065), mat_idx=0, uv_scale=3.0)
add_box(bm, uv_layer, (0.312, 0.202, 0.036), (0.0, 0.0, 0.148), mat_idx=0, uv_scale=3.0)

# 2 vertical forged iron banding straps wrapping around the box & lid
for sx in (-0.115, 0.115):
    add_box(bm, uv_layer, (0.024, 0.198, 0.134), (sx, 0.0, 0.067), mat_idx=1, uv_scale=4.0)
    add_box(bm, uv_layer, (0.024, 0.210, 0.040), (sx, 0.0, 0.149), mat_idx=1, uv_scale=4.0)
# 4 iron corner L-brackets at bottom & top
for sx in (-0.148, 0.148):
    for sy in (-0.093, 0.093):
        add_box(bm, uv_layer, (0.018, 0.018, 0.134), (sx, sy, 0.067), mat_idx=1, uv_scale=4.0)

# Front iron lock plate & hinged hasp on -Y face
add_box(bm, uv_layer, (0.056, 0.008, 0.064), (0.0, -0.098, 0.105), mat_idx=1, uv_scale=4.0)
add_box(bm, uv_layer, (0.020, 0.012, 0.048), (0.0, -0.103, 0.132), mat_idx=2, uv_scale=4.0)
# Top iron carrying handle arched across the lid
add_tube(bm, uv_layer, [(-0.055, 0.0, 0.166), (-0.055, 0.0, 0.200), (0.055, 0.0, 0.200), (0.055, 0.0, 0.166)], 0.007, segs=6, samples=8, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cashbox",
        materials=[
            {"name": "tp_cbox_wood",  "rgba": [0.30, 0.18, 0.10, 1.0], "roughness": 0.74},
            {"name": "tp_cbox_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.86},
            {"name": "tp_cbox_brass", "rgba": [0.76, 0.60, 0.24, 1.0], "roughness": 0.34, "metallic": 0.85},
        ],
        donor_map={
            "tp_cbox_wood":  "wood_dark",
            "tp_cbox_iron":  "iron_forged",
            "tp_cbox_brass": "gold_band",
        },
        size_units=32,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
