from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Grilled meat & vegetable kebab skewer resting flat along X
# Slender wooden skewer stick
add_box(bm, uv_layer, (0.300, 0.005, 0.005), (0.0, 0.0, 0.022), mat_idx=0, uv_scale=4.0)

# Alternating chunks of grilled meat (1), red pepper/tomato (2), and green pepper/onion (3)
add_box(bm, uv_layer, (0.036, 0.034, 0.032), (-0.088, 0.0, 0.022), mat_idx=1, bevel=0.007, uv_scale=4.0)
add_box(bm, uv_layer, (0.020, 0.038, 0.036), (-0.052, 0.0, 0.022), mat_idx=2, bevel=0.005, uv_scale=4.0)
add_box(bm, uv_layer, (0.038, 0.036, 0.034), (-0.014, 0.0, 0.022), mat_idx=1, bevel=0.007, uv_scale=4.0)
add_box(bm, uv_layer, (0.018, 0.038, 0.036), ( 0.024, 0.0, 0.022), mat_idx=3, bevel=0.005, uv_scale=4.0)
add_box(bm, uv_layer, (0.036, 0.034, 0.032), ( 0.062, 0.0, 0.022), mat_idx=1, bevel=0.007, uv_scale=4.0)
add_box(bm, uv_layer, (0.020, 0.034, 0.032), ( 0.098, 0.0, 0.022), mat_idx=2, bevel=0.005, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="meat_skewer",
        materials=[
            {"name": "tp_skewer_stick", "rgba": [0.68, 0.52, 0.30, 1.0], "roughness": 0.85},
            {"name": "tp_skewer_meat",  "rgba": [0.48, 0.24, 0.12, 1.0], "roughness": 0.52},
            {"name": "tp_skewer_red",   "rgba": [0.84, 0.18, 0.14, 1.0], "roughness": 0.44},
            {"name": "tp_skewer_green", "rgba": [0.24, 0.54, 0.20, 1.0], "roughness": 0.50},
        ],
        donor_map={
            "tp_skewer_stick": ["/res/Stage/R_SP107/R02_00.arc", "model.bmd", "Z_Wood"],
            "tp_skewer_meat":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_skewer_red":   ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_skewer_green": ["/res/Stage/D_MN05A/R50_00.arc", "model.bmd", "Q_Moss_LT"],
        },
        size_units=30,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
