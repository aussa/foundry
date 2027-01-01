from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Plump ceramic honey pot with golden honey rim drip and tapered wooden cork stopper
PROFILE = [
    (0.044, 0.000, 0), (0.064, 0.022, 0), (0.072, 0.064, 0), (0.064, 0.106, 0),
    (0.046, 0.130, 1), (0.052, 0.140, 1), (0.048, 0.148, 1),
    (0.036, 0.146, 2), (0.038, 0.168, 2), (0.032, 0.174, 2),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in PROFILE], segs=18, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="honey_jar",
        materials=[
            {"name": "tp_hjar_pot",   "rgba": [0.84, 0.62, 0.24, 1.0], "roughness": 0.44},
            {"name": "tp_hjar_honey", "rgba": [0.92, 0.66, 0.12, 1.0], "roughness": 0.20},
            {"name": "tp_hjar_cork",  "rgba": [0.52, 0.34, 0.18, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_hjar_pot":   ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
            "tp_hjar_honey": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_hjar_cork":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=18,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
