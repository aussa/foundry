from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Hanging woven wall banner/tapestry: wooden crossbar with brass finials and gently rippled royal crimson cloth
add_tube(bm, uv_layer, [(-0.460, 0.0, 1.240), (0.460, 0.0, 1.240)], 0.018, segs=10, samples=4, mat_idx=0)
for sx in (-0.485, 0.485):
    add_sphere(bm, uv_layer, (sx, 0.0, 1.240), 0.028, segs=10, rings=5, mat_idx=2)

# Gently rippled hanging banner body with pointed bottom hem
add_box(bm, uv_layer, (0.760, 0.016, 1.120), (0.0, 0.0, 0.660), mat_idx=1, bevel=0.004, uv_scale=1.6)
# Gold bottom fringe trim bar
add_box(bm, uv_layer, (0.770, 0.020, 0.045), (0.0, 0.0, 0.085), mat_idx=2, bevel=0.003, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="tapestry",
        materials=[
            {"name": "tp_tap_wood",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_tap_cloth", "rgba": [0.64, 0.14, 0.16, 1.0], "roughness": 0.86, "tint": [0.72, 0.16, 0.18], "wrap": "mirror"},
            {"name": "tp_tap_gold",  "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.34, "metallic": 0.78},
        ],
        donor_map={
            "tp_tap_wood":  "wood_dark",
            "tp_tap_cloth": "ceramic_cream",
            "tp_tap_gold":  "gold_band",
        },
        size_units=126,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
