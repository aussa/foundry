from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Open rolled-down burlap sack filled with a domed mound of golden grain
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.175, 0.000), (0.235, 0.045), (0.258, 0.175), (0.242, 0.320), (0.256, 0.390), (0.268, 0.425)],
    wall_thickness=0.022, floor_z=0.310, segs=18, mat_fn=0, u_fn=2.0,
)
# Domed mound of golden grain resting inside the open sack
add_lathe(bm, uv_layer, [(0.230, 0.350), (0.215, 0.395), (0.140, 0.445), (0.045, 0.470), (0.006, 0.475)], segs=18, mat_fn=1, u_fn=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="sack_open",
        materials=[
            {"name": "tp_sopen_burlap", "rgba": [0.70, 0.58, 0.42, 1.0], "roughness": 0.90, "tint": [0.78, 0.66, 0.48], "wrap": "mirror"},
            {"name": "tp_sopen_grain",  "rgba": [0.88, 0.72, 0.34, 1.0], "roughness": 0.88, "wrap": "repeat"},
        ],
        donor_map={
            "tp_sopen_burlap": "ceramic_cream",
            "tp_sopen_grain":  "cheese_yellow",
        },
        size_units=54,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
