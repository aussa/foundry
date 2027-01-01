from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Roadside Hyrule stone offering shrine: stepped plinth, carved stone alcove with recessed offering shelf & votive candle,
# pitched overhanging stone roof with top finial
# 1. Stepped stone base plinth (z = 0..0.34)
add_box(bm, uv_layer, (0.76, 0.64, 0.14), (0.0, 0.0, 0.07), mat_idx=0, bevel=0.014, uv_scale=1.5)
add_box(bm, uv_layer, (0.62, 0.52, 0.20), (0.0, 0.0, 0.24), mat_idx=0, bevel=0.012, uv_scale=1.5)

# 2. Hollow stone shrine alcove (open on front -Y, z = 0.34..0.94)
add_box(bm, uv_layer, (0.52, 0.12, 0.60), (0.0,  0.16, 0.64), mat_idx=0, uv_scale=1.5)  # back wall
for sx in (-0.21, 0.21):
    add_box(bm, uv_layer, (0.10, 0.44, 0.60), (sx, 0.0, 0.64), mat_idx=0, uv_scale=1.5)  # side walls

# 3. Overhanging pitched stone roof & carved spire finial (z = 0.94..1.38)
add_box(bm, uv_layer, (0.74, 0.64, 0.08), (0.0, 0.0, 0.98), mat_idx=1, bevel=0.014, uv_scale=1.5)
add_lathe(bm, uv_layer, [(0.002, 1.02), (0.44, 1.02), (0.18, 1.24), (0.06, 1.32), (0.002, 1.38)], segs=4, mat_idx=1)

# 4. Small ceremonial gold offering dish & glowing votive candle resting inside the alcove (z = 0.34)
add_hollow_lathe(bm, uv_layer, [(0.055, 0.34), (0.085, 0.38)], wall_thickness=0.008, floor_z=0.35, segs=12, mat_idx=2, center=(0.0, -0.02, 0.0))
add_lathe(bm, uv_layer, [(0.002, 0.35), (0.024, 0.35), (0.022, 0.46), (0.002, 0.46)], segs=10, mat_idx=3, center=(0.0, -0.02, 0.0))
add_sphere(bm, uv_layer, (0.0, -0.02, 0.49), 0.014, segs=8, rings=5, scale=(0.7, 0.7, 1.6), mat_idx=4)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="shrine_small",
        materials=[
            {"name": "tp_shrn_stone", "rgba": [0.42, 0.41, 0.39, 1.0], "roughness": 0.90},
            {"name": "tp_shrn_roof",  "rgba": [0.34, 0.35, 0.36, 1.0], "roughness": 0.88, "tint": [0.76, 0.78, 0.80]},
            {"name": "tp_shrn_gold",  "rgba": [0.80, 0.64, 0.24, 1.0], "roughness": 0.32, "metallic": 0.88},
            {"name": "tp_shrn_wax",   "rgba": [0.90, 0.85, 0.72, 1.0], "roughness": 0.65, "tint": [0.94, 0.90, 0.78]},
            {"name": "tp_shrn_flame", "rgba": [0.98, 0.68, 0.14, 1.0], "roughness": 0.20, "tint": [1.00, 0.72, 0.18]},
        ],
        donor_map={
            "tp_shrn_stone": "stone_dark",
            "tp_shrn_roof":  "stone_dark",
            "tp_shrn_gold":  "gold_band",
            "tp_shrn_wax":   "ceramic_cream",
            "tp_shrn_flame": "ceramic_cream",
        },
        size_units=140,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
