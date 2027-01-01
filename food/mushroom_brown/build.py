from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Edible forest porcini/chestnut mushroom: chunky cream stalk and broad warm brown cap
STEM_PROF = [
    (0.022, 0.000), (0.028, 0.018), (0.024, 0.048), (0.020, 0.078), (0.022, 0.095),
]
add_lathe(bm, uv_layer, STEM_PROF, segs=12, mat_fn=1)

CAP_PROF = [
    (0.020, 0.088), (0.058, 0.090), (0.072, 0.098),
    (0.068, 0.118), (0.048, 0.136), (0.022, 0.146), (0.004, 0.148),
]
add_lathe(bm, uv_layer, CAP_PROF, segs=18, mat_fn=0, u_fn=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mushroom_brown",
        materials=[
            {"name": "tp_mushb_cap",  "rgba": [0.48, 0.30, 0.16, 1.0], "roughness": 0.58},
            {"name": "tp_mushb_stem", "rgba": [0.88, 0.82, 0.72, 1.0], "roughness": 0.76},
        ],
        donor_map={
            "tp_mushb_cap":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_mushb_stem": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=15,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
