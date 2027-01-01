from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall tapered wooden plunger butter churn with 3 iron hoops, recessed lid, and wooden dasher staff
CHURN = [
    (0.155, 0.000, 0),
    (0.152, 0.080, 1), (0.156, 0.084, 1), (0.154, 0.116, 1), (0.150, 0.120, 0),
    (0.136, 0.340, 1), (0.140, 0.344, 1), (0.138, 0.376, 1), (0.134, 0.380, 0),
    (0.118, 0.590, 1), (0.122, 0.594, 1), (0.120, 0.626, 1), (0.116, 0.630, 0),
    (0.112, 0.680, 0), (0.104, 0.680, 0), (0.104, 0.660, 0),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in CHURN], segs=18, mat_fn=lambda i: CHURN[i][2], u_fn=2.0)

# Wooden dasher plunger staff rising out of the center lid
add_tube(bm, uv_layer, [(0.0, 0.0, 0.650), (0.0, 0.0, 1.040)], [0.014, 0.016], segs=10, samples=4, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="butter_churn",
        materials=[
            {"name": "tp_churn_wood",  "rgba": [0.50, 0.32, 0.16, 1.0], "roughness": 0.80},
            {"name": "tp_churn_iron",  "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
            {"name": "tp_churn_staff", "rgba": [0.64, 0.46, 0.26, 1.0], "roughness": 0.74},
        ],
        donor_map={
            "tp_churn_wood":  "wood_dark",
            "tp_churn_iron":  "iron_forged",
            "tp_churn_staff": "wood_plank",
        },
        size_units=104,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
