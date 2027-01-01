from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall-mounted framed parchment world map in a dark wooden frame with brass corner plates
add_box(bm, uv_layer, (0.880, 0.024, 0.620), (0.0,  0.000, 0.310), mat_idx=0, bevel=0.003, uv_scale=2.0)
add_box(bm, uv_layer, (0.780, 0.012, 0.520), (0.0, -0.012, 0.310), mat_idx=1, uv_scale=1.2)
# 4 wooden frame rails
add_box(bm, uv_layer, (0.900, 0.038, 0.050), ( 0.000, -0.012, 0.595), mat_idx=0, bevel=0.005, uv_scale=2.5)
add_box(bm, uv_layer, (0.900, 0.038, 0.050), ( 0.000, -0.012, 0.025), mat_idx=0, bevel=0.005, uv_scale=2.5)
add_box(bm, uv_layer, (0.050, 0.038, 0.620), (-0.425, -0.012, 0.310), mat_idx=0, bevel=0.005, uv_scale=2.5)
add_box(bm, uv_layer, (0.050, 0.038, 0.620), ( 0.425, -0.012, 0.310), mat_idx=0, bevel=0.005, uv_scale=2.5)
# 4 brass corner brackets
for sx in (-0.425, 0.425):
    for sz in (0.025, 0.595):
        add_box(bm, uv_layer, (0.062, 0.044, 0.062), (sx, -0.014, sz), mat_idx=2, bevel=0.003, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="framed_map",
        materials=[
            {"name": "tp_fmap_wood",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_fmap_paper", "rgba": [0.88, 0.80, 0.62, 1.0], "roughness": 0.84, "tint": [0.92, 0.82, 0.64], "wrap": "clamp"},
            {"name": "tp_fmap_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.30, "metallic": 0.85},
        ],
        donor_map={
            "tp_fmap_wood":  "wood_dark",
            "tp_fmap_paper": "ceramic_cream",
            "tp_fmap_brass": "gold_ornate",
        },
        size_units=90,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
