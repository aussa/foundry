from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Worn wooden chopping board with beveled edges and paddle handle
add_box(bm, uv_layer, (0.300, 0.210, 0.024), (-0.030, 0.0, 0.012), mat_idx=0, bevel=0.004, uv_scale=2.5)
add_box(bm, uv_layer, (0.110, 0.056, 0.020), ( 0.165, 0.0, 0.012), mat_idx=0, bevel=0.004, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cutting_board",
        materials=[
            {"name": "tp_cboard_wood", "rgba": [0.58, 0.40, 0.22, 1.0], "roughness": 0.82, "wrap": "mirror"},
        ],
        donor_map={"tp_cboard_wood": "wood_plank"},
        size_units=40,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
