from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Whole wax-rind cheese wheel with slightly bulged barrel sides and beveled top/bottom rims
PROFILE = [
    (0.148, 0.000), (0.162, 0.010), (0.172, 0.036), (0.174, 0.055),
    (0.172, 0.074), (0.162, 0.100), (0.148, 0.110),
]
add_lathe(bm, uv_layer, PROFILE, segs=24, mat_fn=0, u_fn=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cheese_wheel",
        materials=[
            {"name": "tp_cwheel_rind", "rgba": [0.84, 0.56, 0.18, 1.0], "roughness": 0.45},
        ],
        donor_map={
            "tp_cwheel_rind": ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
        },
        size_units=35,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
