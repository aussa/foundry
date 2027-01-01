from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Scholar's writing desk: thick desktop, left & right drawer pedestals with 3 drawers each & brass knobs, and modesty panel
add_box(bm, uv_layer, (1.360, 0.720, 0.052), (0.0, 0.0, 0.754), mat_idx=1, bevel=0.007, uv_scale=1.6)
add_box(bm, uv_layer, (0.640, 0.032, 0.540), (0.0, 0.28, 0.450), mat_idx=0, uv_scale=1.8)
for sx in (-0.46, 0.46):
    add_box(bm, uv_layer, (0.360, 0.640, 0.728), (sx, 0.0, 0.364), mat_idx=0, bevel=0.005, uv_scale=1.8)
    for dz in (0.16, 0.38, 0.60):
        add_box(bm, uv_layer, (0.300, 0.022, 0.175), (sx, -0.326, dz), mat_idx=1, bevel=0.004, uv_scale=2.2)
        add_sphere(bm, uv_layer, (sx, -0.344, dz), 0.015, segs=8, rings=4, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="desk_writing",
        materials=[
            {"name": "tp_desk_body",  "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_desk_top",   "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.74},
            {"name": "tp_desk_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_desk_body":  "wood_dark",
            "tp_desk_top":   "wood_plank",
            "tp_desk_brass": "gold_ornate",
        },
        size_units=136,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
