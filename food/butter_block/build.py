from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved pale-yellow butter block resting on a folded parchment wrapper
add_box(bm, uv_layer, (0.145, 0.095, 0.006), (0.0, 0.0, 0.003), mat_idx=1, bevel=0.001, uv_scale=4.0)
add_box(bm, uv_layer, (0.115, 0.068, 0.048), (0.0, 0.0, 0.030), mat_idx=0, bevel=0.005, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="butter_block",
        materials=[
            {"name": "tp_butter_body", "rgba": [0.96, 0.88, 0.48, 1.0], "roughness": 0.42},
            {"name": "tp_butter_wrap", "rgba": [0.92, 0.88, 0.78, 1.0], "roughness": 0.84},
        ],
        donor_map={
            "tp_butter_body": ["/res/Object/SnowSoup.arc", "y2ndsoup.bmd", "W_2ndSoup"],
            "tp_butter_wrap": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=15,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
