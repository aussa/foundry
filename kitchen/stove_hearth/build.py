from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy cast-iron kitchen stove: 4 stubby legs, firebox body with hinged iron door, stovetop burner rings, and stovepipe chimney
# 4 corner legs
for sx in (-0.34, 0.34):
    for sy in (-0.24, 0.24):
        add_box(bm, uv_layer, (0.075, 0.075, 0.160), (sx, sy, 0.080), mat_idx=0, bevel=0.005, uv_scale=2.0)

# Main cast-iron firebox body & overhanging stovetop plate
add_box(bm, uv_layer, (0.760, 0.560, 0.580), (0.0, 0.0, 0.450), mat_idx=0, bevel=0.010, uv_scale=2.0)
add_box(bm, uv_layer, (0.820, 0.620, 0.045), (0.0, 0.0, 0.762), mat_idx=0, bevel=0.006, uv_scale=2.0)

# Front firebox door + brass latch handle (-Y face)
add_box(bm, uv_layer, (0.340, 0.030, 0.260), (-0.140, -0.288, 0.480), mat_idx=0, bevel=0.005, uv_scale=2.5)
add_box(bm, uv_layer, (0.024, 0.035, 0.075), ( 0.005, -0.312, 0.480), mat_idx=1, bevel=0.003, uv_scale=4.0)

# Two raised stovetop burner plates
for bx in (-0.18, 0.18):
    add_lathe(bm, uv_layer, [(0.115, 0.784), (0.110, 0.798)], segs=16, mat_fn=0, u_fn=2.0)

# Rear vertical stovepipe chimney
add_lathe(bm, uv_layer, [(0.095, 0.784), (0.095, 1.380), (0.105, 1.400)], segs=14, mat_fn=0, u_fn=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="stove_hearth",
        materials=[
            {"name": "tp_stove_iron",  "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.46, "metallic": 0.84, "wrap": "mirror"},
            {"name": "tp_stove_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_stove_iron":  "iron_forged",
            "tp_stove_brass": "gold_ornate",
        },
        size_units=140,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
