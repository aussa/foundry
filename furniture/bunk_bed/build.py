from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Barracks wooden bunk bed: 4 tall posts, lower & upper bunks with mattresses/blankets,
# FULL 4-sided upper guard rails connected to the posts, frame & ladder, and side ladder!
for sx in (-0.48, 0.48):
    for sy in (-0.98, 0.98):
        add_box(bm, uv_layer, (0.075, 0.075, 1.880), (sx, sy, 0.940), mat_idx=0, bevel=0.005, uv_scale=1.4)

# Lower & upper bunk frames, mattresses, blankets, and pillows
for bz in (0.34, 1.24):
    add_box(bm, uv_layer, (0.960, 1.960, 0.120), (0.0, 0.0, bz), mat_idx=0, bevel=0.004, uv_scale=1.4)
    add_box(bm, uv_layer, (0.880, 1.880, 0.150), (0.0, 0.0, bz + 0.13), mat_idx=2, bevel=0.022, uv_scale=1.4)
    add_box(bm, uv_layer, (0.900, 1.380, 0.165), (0.0, -0.24, bz + 0.14), mat_idx=1, bevel=0.024, uv_scale=1.4)
    add_sphere(bm, uv_layer, (0.0, 0.72, bz + 0.25), 0.18, segs=10, rings=5, scale=(1.6, 0.8, 0.36), mat_idx=2)

# All 4 sides of the upper bunk guarded & solidly connected to the 4 corner posts and frame!
# Head (+Y) and foot (-Y) guard rails
for sy in (-0.98, 0.98):
    add_box(bm, uv_layer, (0.960, 0.042, 0.055), (0.0, sy, 1.66), mat_idx=0, uv_scale=1.8)
    for gx in (-0.24, 0.00, 0.24):
        add_box(bm, uv_layer, (0.032, 0.032, 0.380), (gx, sy, 1.47), mat_idx=0, uv_scale=2.0)
# Back (+X) full-length guard rail
add_box(bm, uv_layer, (0.042, 1.960, 0.055), (0.48, 0.0, 1.66), mat_idx=0, uv_scale=1.8)
for gy in (-0.50, 0.00, 0.50):
    add_box(bm, uv_layer, (0.032, 0.032, 0.380), (0.48, gy, 1.47), mat_idx=0, uv_scale=2.0)
# Front (-X) guard rail spanning from +Y post (+0.98) directly into the ladder stile (-0.46) with vertical balusters
add_box(bm, uv_layer, (0.042, 1.480, 0.055), (-0.48, 0.26, 1.66), mat_idx=0, uv_scale=1.8)
for gy in (-0.10, 0.30, 0.65):
    add_box(bm, uv_layer, (0.032, 0.032, 0.380), (-0.48, gy, 1.47), mat_idx=0, uv_scale=2.0)

# Side ladder on -X rising cleanly to z=1.68 so the front guard rail joins the ladder stile
for ly in (-0.86, -0.46):
    add_box(bm, uv_layer, (0.042, 0.042, 1.680), (-0.50, ly, 0.840), mat_idx=0, uv_scale=2.0)
for rz in (0.28, 0.56, 0.84, 1.12, 1.40):
    add_box(bm, uv_layer, (0.028, 0.400, 0.028), (-0.50, -0.66, rz), mat_idx=0, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bunk_bed",
        materials=[
            {"name": "tp_bunk_wood",    "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.82},
            {"name": "tp_bunk_blanket", "rgba": [0.24, 0.34, 0.46, 1.0], "roughness": 0.90, "tint": [0.28, 0.40, 0.54]},
            {"name": "tp_bunk_linen",   "rgba": [0.90, 0.88, 0.80, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_bunk_wood":    "wood_dark",
            "tp_bunk_blanket": "ceramic_cream",
            "tp_bunk_linen":   "ceramic_cream",
        },
        size_units=204,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
