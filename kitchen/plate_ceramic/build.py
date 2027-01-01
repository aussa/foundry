from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Glazed ceramic dinner plate with subtle cobalt-blue decorative rim band
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.082, 0.000), (0.118, 0.010), (0.134, 0.022), (0.132, 0.025)],
    wall_thickness=0.007, floor_z=0.010, segs=22, mat_fn=0, u_fn=2.0,
)
# Decorative glazed rim trim ring (open ring, no caps so the plate stays concave/empty!)
add_lathe(bm, uv_layer, [(0.123, 0.024), (0.132, 0.026), (0.123, 0.027)], segs=22, mat_fn=1, u_fn=3.0, cap_bot=False, cap_top=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="plate_ceramic",
        materials=[
            {"name": "tp_pcer_body", "rgba": [0.92, 0.90, 0.84, 1.0], "roughness": 0.26, "wrap": "mirror"},
            {"name": "tp_pcer_trim", "rgba": [0.24, 0.42, 0.68, 1.0], "roughness": 0.24, "tint": [0.28, 0.46, 0.78]},
        ],
        donor_map={
            "tp_pcer_body": "ceramic_cream",
            "tp_pcer_trim": "ceramic_cream",
        },
        size_units=27,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
