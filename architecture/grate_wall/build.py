from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Barred iron ventilation/sewer wall grate (0.96w x 0.78h, genuinely open see-through):
# chiseled stone surround frame + 6 heavy vertical forged iron bars & 2 horizontal tie bars
# 1. Chiseled stone wall surround frame
add_box(bm, uv_layer, (0.96, 0.18, 0.10), (0.0, 0.0, 0.05), mat_idx=0, bevel=0.010, uv_scale=2.0)
add_box(bm, uv_layer, (0.96, 0.18, 0.10), (0.0, 0.0, 0.73), mat_idx=0, bevel=0.010, uv_scale=2.0)
for sx in (-0.43, 0.43):
    add_box(bm, uv_layer, (0.10, 0.18, 0.58), (sx, 0.0, 0.39), mat_idx=0, bevel=0.010, uv_scale=2.0)

# 2. 6 heavy vertical forged iron bars spanning z = 0.08..0.70
for i in range(6):
    bx = -0.30 + i * 0.12
    add_tube(bm, uv_layer, [(bx, 0.0, 0.08), (bx, 0.0, 0.70)], 0.014, segs=6, samples=2, mat_idx=1)
# 2 horizontal iron tie bars spanning x = -0.40..+0.40
for sz in (0.28, 0.50):
    add_box(bm, uv_layer, (0.80, 0.032, 0.024), (0.0, 0.0, sz), mat_idx=1, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="grate_wall",
        materials=[
            {"name": "tp_gwal_stone", "rgba": [0.40, 0.39, 0.37, 1.0], "roughness": 0.90},
            {"name": "tp_gwal_iron",  "rgba": [0.21, 0.22, 0.24, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_gwal_stone": "stone_dark",
            "tp_gwal_iron":  "iron_forged",
        },
        size_units=96,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
