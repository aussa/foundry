from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Long grand castle banquet table: thick beveled oak top, twin heavy carved trestle pedestals, and massive lower beam
add_box(bm, uv_layer, (2.400, 1.020, 0.072), (0.0, 0.0, 0.764), mat_idx=0, bevel=0.009, uv_scale=1.2)
add_box(bm, uv_layer, (2.180, 0.840, 0.080), (0.0, 0.0, 0.692), mat_idx=1, bevel=0.005, uv_scale=1.4)
for sx in (-0.820, 0.820):
    add_box(bm, uv_layer, (0.140, 0.780, 0.085), (sx, 0.0, 0.042), mat_idx=1, bevel=0.008, uv_scale=1.6)
    add_box(bm, uv_layer, (0.120, 0.520, 0.610), (sx, 0.0, 0.380), mat_idx=1, bevel=0.008, uv_scale=1.6)
add_box(bm, uv_layer, (1.760, 0.110, 0.120), (0.0, 0.0, 0.220), mat_idx=1, bevel=0.006, uv_scale=1.6)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="table_banquet",
        materials=[
            {"name": "tp_tbanq_top",  "rgba": [0.52, 0.34, 0.18, 1.0], "roughness": 0.76},
            {"name": "tp_tbanq_base", "rgba": [0.38, 0.22, 0.12, 1.0], "roughness": 0.84},
        ],
        donor_map={
            "tp_tbanq_top":  "wood_plank",
            "tp_tbanq_base": "wood_dark",
        },
        size_units=240,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
