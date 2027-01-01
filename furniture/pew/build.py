from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Temple/chapel wooden pew: carved end-cheeks, long plank seat, paneled backrest, and lower kneeler bar
add_box(bm, uv_layer, (2.100, 0.420, 0.048), (0.0, -0.02, 0.450), mat_idx=1, bevel=0.006, uv_scale=1.4)
add_box(bm, uv_layer, (2.100, 0.048, 0.480), (0.0,  0.18, 0.710), mat_idx=1, bevel=0.006, uv_scale=1.4)
add_box(bm, uv_layer, (2.140, 0.068, 0.055), (0.0,  0.18, 0.960), mat_idx=0, bevel=0.008, uv_scale=1.6)
# Twin carved end-cheeks & center support
for sx in (-1.04, 1.04):
    add_box(bm, uv_layer, (0.068, 0.520, 0.940), (sx, 0.00, 0.470), mat_idx=0, bevel=0.008, uv_scale=1.6)
add_box(bm, uv_layer, (0.055, 0.420, 0.440), (0.0, -0.02, 0.220), mat_idx=0, uv_scale=1.8)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pew",
        materials=[
            {"name": "tp_pew_frame", "rgba": [0.40, 0.24, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_pew_plank", "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.76},
        ],
        donor_map={
            "tp_pew_frame": "wood_dark",
            "tp_pew_plank": "wood_plank",
        },
        size_units=216,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
