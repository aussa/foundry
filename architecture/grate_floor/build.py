from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Forged iron sewer/drainage floor grate (1.0 x 1.0, genuinely open see-through): heavy riveted outer iron frame,
# 7 parallel heavy iron grate bars, and 2 perpendicular cross-tie bars
# Outer frame (1.0 x 1.0 x 0.055)
for sy in (-0.46, 0.46):
    add_box(bm, uv_layer, (1.00, 0.08, 0.055), (0.0, sy, 0.0275), mat_idx=0, bevel=0.005, uv_scale=2.0)
for sx in (-0.46, 0.46):
    add_box(bm, uv_layer, (0.08, 0.84, 0.055), (sx, 0.0, 0.0275), mat_idx=0, bevel=0.005, uv_scale=2.0)

# 7 parallel heavy iron bars spanning Y (-0.43..+0.43)
for i in range(7):
    bx = -0.345 + i * 0.115
    add_box(bm, uv_layer, (0.026, 0.86, 0.042), (bx, 0.0, 0.025), mat_idx=0, uv_scale=3.0)
# 2 cross-tie bars spanning X
for sy in (-0.16, 0.16):
    add_box(bm, uv_layer, (0.86, 0.024, 0.032), (0.0, sy, 0.022), mat_idx=0, uv_scale=3.0)

# 4 corner iron mounting rivets
for sx in (-0.46, 0.46):
    for sy in (-0.46, 0.46):
        add_sphere(bm, uv_layer, (sx, sy, 0.056), 0.014, segs=6, rings=4, scale=(1.0, 1.0, 0.5), mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="grate_floor",
        materials=[
            {"name": "tp_gflr_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_gflr_iron": "iron_forged",
        },
        size_units=100,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
