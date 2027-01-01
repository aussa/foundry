from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy timber mine tunnel shoring frame (2.40w x 2.50h): 2 massive battered vertical timber posts,
# heavy overhead cap beam, diagonal corner knee braces, and forged iron strap brackets
# 1. Left & right massive timber posts (slightly battered inward toward top)
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 1.12, 0.0, 0.0), (sx * 0.96, 0.0, 2.30)], 0.115, segs=6, samples=2, mat_idx=0)
    # Stone/wood base foot block
    add_box(bm, uv_layer, (0.30, 0.30, 0.12), (sx * 1.12, 0.0, 0.06), mat_idx=0, bevel=0.010, uv_scale=1.5)
    # Diagonal corner knee brace
    add_tube(bm, uv_layer, [(sx * 0.99, 0.0, 1.65), (sx * 0.45, 0.0, 2.28)], 0.075, segs=6, samples=2, mat_idx=0)
    # Forged iron joint strap at top corner
    add_box(bm, uv_layer, (0.26, 0.26, 0.08), (sx * 0.96, 0.0, 2.22), mat_idx=1, uv_scale=3.0)

# 2. Heavy overhead horizontal cap beam (z = 2.28..2.52)
add_box(bm, uv_layer, (2.44, 0.24, 0.24), (0.0, 0.0, 2.40), mat_idx=0, bevel=0.014, uv_scale=1.2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="support_beam_mine",
        materials=[
            {"name": "tp_sbm_wood", "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.84},
            {"name": "tp_sbm_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_sbm_wood": "wood_dark",
            "tp_sbm_iron": "iron_forged",
        },
        size_units=255,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
