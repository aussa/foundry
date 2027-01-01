from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Foot-pedal sharpening grindstone: heavy timber A-frame trestle, thick stone grinding wheel on iron axle, hand crank & foot treadle
# 1. Heavy timber A-frame stand (4 splayed legs + 2 top horizontal rails + lower stretcher)
for sx in (-0.16, 0.16):
    add_tube(bm, uv_layer, [(sx, -0.34, 0.0), (sx, -0.18, 0.62)], 0.026, segs=6, samples=2, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.34, 0.0), (sx,  0.18, 0.62)], 0.026, segs=6, samples=2, mat_idx=0)
    add_box(bm, uv_layer, (0.052, 0.48, 0.056), (sx, 0.0, 0.62), mat_idx=0, uv_scale=2.0)
# Crossbars connecting left & right frames
for sy, sz in ((-0.26, 0.24), (0.26, 0.24), (-0.20, 0.62), (0.20, 0.62)):
    add_box(bm, uv_layer, (0.36, 0.044, 0.044), (0.0, sy, sz), mat_idx=0, uv_scale=2.0)

# 2. Thick circular sandstone grinding wheel centered at (0, 0, 0.66), rotating around X axis
add_tube(bm, uv_layer, [(-0.075, 0.0, 0.66), (0.075, 0.0, 0.66)], 0.29, segs=22, samples=2, mat_idx=1)
# Forged iron axle passing through wheel & both top timber rails
add_tube(bm, uv_layer, [(-0.24, 0.0, 0.66), (0.26, 0.0, 0.66)], 0.018, segs=8, samples=2, mat_idx=2)
# Crank arm + wooden grip on the +X side
add_tube(bm, uv_layer, [(0.25, 0.0, 0.66), (0.25, -0.11, 0.56)], 0.012, segs=6, samples=2, mat_idx=2)
add_tube(bm, uv_layer, [(0.25, -0.11, 0.56), (0.34, -0.11, 0.56)], 0.014, segs=8, samples=2, mat_idx=0)

# 3. Foot treadle board & connecting rod on -X side
add_box(bm, uv_layer, (0.14, 0.42, 0.022), (-0.18, -0.06, 0.14), mat_idx=0, uv_scale=2.5)
add_tube(bm, uv_layer, [(-0.22, 0.0, 0.66), (-0.22, -0.06, 0.15)], 0.008, segs=6, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="grindstone",
        materials=[
            {"name": "tp_grind_wood",  "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_grind_stone", "rgba": [0.58, 0.55, 0.48, 1.0], "roughness": 0.90, "tint": [0.78, 0.74, 0.66]},
            {"name": "tp_grind_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.88},
        ],
        donor_map={
            "tp_grind_wood":  "wood_plank",
            "tp_grind_stone": "stone_dark",
            "tp_grind_iron":  "iron_forged",
        },
        size_units=96,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
