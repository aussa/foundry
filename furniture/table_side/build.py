from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Small bedside nightstand: 4 legs, overhanging beveled top, upper drawer with brass knob, and lower open shelf
for sx in (-0.21, 0.21):
    for sy in (-0.18, 0.18):
        add_box(bm, uv_layer, (0.044, 0.044, 0.560), (sx, sy, 0.280), mat_idx=0, bevel=0.004, uv_scale=2.0)
# Top surface, drawer box, and lower shelf
add_box(bm, uv_layer, (0.500, 0.440, 0.036), (0.0, 0.0, 0.578), mat_idx=1, bevel=0.005, uv_scale=2.0)
add_box(bm, uv_layer, (0.440, 0.380, 0.165), (0.0, 0.0, 0.478), mat_idx=0, bevel=0.004, uv_scale=2.0)
add_box(bm, uv_layer, (0.430, 0.370, 0.028), (0.0, 0.0, 0.145), mat_idx=1, bevel=0.003, uv_scale=2.0)
# Drawer front panel + brass knob on -Y
add_box(bm, uv_layer, (0.370, 0.022, 0.125), (0.0, -0.195, 0.478), mat_idx=1, bevel=0.004, uv_scale=2.5)
add_sphere(bm, uv_layer, (0.0, -0.214, 0.478), 0.015, segs=8, rings=4, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="table_side",
        materials=[
            {"name": "tp_tside_body",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_tside_top",   "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.74},
            {"name": "tp_tside_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_tside_body":  "wood_dark",
            "tp_tside_top":   "wood_plank",
            "tp_tside_brass": "gold_ornate",
        },
        size_units=60,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
