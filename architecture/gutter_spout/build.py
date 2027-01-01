from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Gothic castle roof waterspout / gargoyle-style stone & iron drainage spout projecting forward (-Y) from a wall mount
# 1. Wall-mounted stone backing plate & stepped corbel bracket (y = 0..0.14)
add_box(bm, uv_layer, (0.28, 0.12, 0.34), (0.0, 0.06, 0.17), mat_idx=0, bevel=0.012, uv_scale=2.0)
add_box(bm, uv_layer, (0.20, 0.26, 0.16), (0.0, -0.06, 0.12), mat_idx=0, bevel=0.010, uv_scale=2.0)

# 2. Hollow U-shaped projecting stone/iron waterspout trough (y = 0.0 down to -0.68, pitched slightly downward)
# Bottom channel floor + left/right raised side walls (open top trough!)
add_box(bm, uv_layer, (0.14, 0.68, 0.032), (0.0, -0.34, 0.185), mat_idx=1, uv_scale=2.5)
for sx in (-0.062, 0.062):
    add_box(bm, uv_layer, (0.024, 0.68, 0.088), (sx, -0.34, 0.230), mat_idx=1, uv_scale=2.5)
# Flared gothic snout lip & decorative iron collar band near the tip
add_box(bm, uv_layer, (0.17, 0.05, 0.11), (0.0, -0.58, 0.225), mat_idx=1, bevel=0.006, uv_scale=3.0)
# Carved stone gargoyle brow/ears flanking the spout base
for sx in (-0.11, 0.11):
    add_tube(bm, uv_layer, [(sx, -0.04, 0.24), (sx * 1.4, -0.14, 0.34)], [0.026, 0.008], segs=6, samples=2, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="gutter_spout",
        materials=[
            {"name": "tp_gout_stone", "rgba": [0.40, 0.39, 0.37, 1.0], "roughness": 0.90},
            {"name": "tp_gout_iron",  "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.44, "metallic": 0.86},
        ],
        donor_map={
            "tp_gout_stone": "stone_dark",
            "tp_gout_iron":  "iron_forged",
        },
        size_units=80,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
