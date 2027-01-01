from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved stone & timber fireplace hearth surround: raised hearth slab, twin stone jamb pillars, lintel, and heavy wooden mantel shelf
add_box(bm, uv_layer, (1.960, 0.780, 0.120), (0.0, -0.06, 0.060), mat_idx=0, bevel=0.010, uv_scale=1.2)
# Back firebox wall + twin side stone jambs + stone lintel
add_box(bm, uv_layer, (1.640, 0.160, 1.240), (0.0,  0.24, 0.740), mat_idx=0, uv_scale=1.2)
for sx in (-0.64, 0.64):
    add_box(bm, uv_layer, (0.360, 0.620, 1.240), (sx, 0.00, 0.740), mat_idx=0, bevel=0.010, uv_scale=1.2)
add_box(bm, uv_layer, (1.680, 0.640, 0.280), (0.0, 0.00, 1.220), mat_idx=0, bevel=0.010, uv_scale=1.2)
# Heavy overhanging carved wooden mantel shelf on top
add_box(bm, uv_layer, (1.880, 0.720, 0.110), (0.0, -0.04, 1.415), mat_idx=1, bevel=0.012, uv_scale=1.4)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="fireplace_mantel",
        materials=[
            {"name": "tp_mantel_stone", "rgba": [0.48, 0.46, 0.44, 1.0], "roughness": 0.86},
            {"name": "tp_mantel_wood",  "rgba": [0.40, 0.24, 0.12, 1.0], "roughness": 0.78},
        ],
        donor_map={
            "tp_mantel_stone": "stone_dark",
            "tp_mantel_wood":  "wood_dark",
        },
        size_units=196,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
