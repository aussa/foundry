from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tavern bar counter: heavy paneled wooden front, overhanging polished oak bar top, and brass foot rail along front
add_box(bm, uv_layer, (2.200, 0.620, 1.000), (0.0, 0.0, 0.500), mat_idx=0, bevel=0.006, uv_scale=1.4)
add_box(bm, uv_layer, (2.320, 0.780, 0.068), (0.0, -0.02, 1.034), mat_idx=1, bevel=0.009, uv_scale=1.4)
# Front recessed wainscoting panels on -Y
for px in (-0.70, 0.00, 0.70):
    add_box(bm, uv_layer, (0.560, 0.028, 0.720), (px, -0.316, 0.520), mat_idx=1, bevel=0.005, uv_scale=1.8)
# Brass foot rail & 3 support brackets along -Y
add_tube(bm, uv_layer, [(-1.02, -0.40, 0.16), (1.02, -0.40, 0.16)], 0.016, segs=8, samples=4, mat_idx=2)
for bx in (-0.90, 0.00, 0.90):
    add_tube(bm, uv_layer, [(bx, -0.31, 0.16), (bx, -0.40, 0.16)], 0.014, segs=6, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="counter_bar",
        materials=[
            {"name": "tp_cbar_body",  "rgba": [0.40, 0.24, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_cbar_top",   "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.68},
            {"name": "tp_cbar_brass", "rgba": [0.80, 0.62, 0.20, 1.0], "roughness": 0.26, "metallic": 0.88},
        ],
        donor_map={
            "tp_cbar_body":  "wood_dark",
            "tp_cbar_top":   "wood_plank",
            "tp_cbar_brass": "gold_ornate",
        },
        size_units=232,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
