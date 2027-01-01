from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Blacksmith's water-filled iron-banded wooden quenching trough on sturdy legs (genuinely hollow with translucent water inside)
# 4 sturdy corner legs (z=0..0.34)
for sx in (-0.40, 0.40):
    for sy in (-0.19, 0.19):
        add_box(bm, uv_layer, (0.060, 0.060, 0.34), (sx, sy, 0.17), mat_idx=0, uv_scale=2.0)

# Hollow trough basin (z=0.30..0.68): bottom floor + 4 thick wooden walls
add_box(bm, uv_layer, (0.90, 0.46, 0.045), (0.0, 0.0, 0.322), mat_idx=0, uv_scale=2.0)
for sy in (-0.21, 0.21):
    add_box(bm, uv_layer, (0.90, 0.042, 0.36), (0.0, sy, 0.50), mat_idx=0, uv_scale=2.0)
for sx in (-0.43, 0.43):
    add_box(bm, uv_layer, (0.042, 0.42, 0.36), (sx, 0.0, 0.50), mat_idx=0, uv_scale=2.0)

# 2 forged iron reinforcement bands wrapping around the trough exterior
for sz in (0.38, 0.62):
    for sy in (-0.234, 0.234):
        add_box(bm, uv_layer, (0.916, 0.010, 0.032), (0.0, sy, sz), mat_idx=1, uv_scale=3.0)
    for sx in (-0.454, 0.454):
        add_box(bm, uv_layer, (0.010, 0.468, 0.032), (sx, 0.0, sz), mat_idx=1, uv_scale=3.0)

# Translucent dark blue-teal quenching water surface inside the trough (z=0.61)
add_box(bm, uv_layer, (0.816, 0.376, 0.012), (0.0, 0.0, 0.605), mat_idx=2, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="quench_trough",
        materials=[
            {"name": "tp_quench_wood",  "rgba": [0.34, 0.22, 0.13, 1.0], "roughness": 0.82},
            {"name": "tp_quench_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.48, "metallic": 0.86},
            {"name": "tp_quench_water", "rgba": [0.14, 0.34, 0.42, 0.72], "roughness": 0.08, "alpha": 0.72, "ior": 1.33, "tint": [0.20, 0.46, 0.56]},
        ],
        donor_map={
            "tp_quench_wood":  "wood_dark",
            "tp_quench_iron":  "iron_forged",
            "tp_quench_water": "glass_smooth",
        },
        size_units=92,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
