from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Hanging rope-and-wheel hoist pulley block: forged iron U-frame housing with top hanging hook,
# grooved wooden/iron sheave wheel on axle pin, and heavy hemp rope threaded over the wheel
cz = 0.26
# 1. Grooved wooden sheave wheel (rotating around Y)
add_tube(bm, uv_layer, [(0.0, -0.028, cz), (0.0, 0.028, cz)], 0.105, segs=16, samples=2, mat_idx=0)
# 2. Forged iron side cheek plates + axle pin + top U-yoke
for sy in (-0.042, 0.042):
    add_box(bm, uv_layer, (0.14, 0.016, 0.24), (0.0, sy, cz + 0.02), mat_idx=1, bevel=0.004, uv_scale=3.0)
add_tube(bm, uv_layer, [(0.0, -0.062, cz), (0.0, 0.062, cz)], 0.016, segs=8, samples=2, mat_idx=1)
add_box(bm, uv_layer, (0.14, 0.10, 0.026), (0.0, 0.0, cz + 0.14), mat_idx=1, uv_scale=3.0)

# 3. Top forged iron hanging hook
hook_pts = [(0.0, 0.0, cz + 0.15), (0.0, 0.0, cz + 0.21), (0.032, 0.0, cz + 0.25), (0.015, 0.0, cz + 0.29), (-0.024, 0.0, cz + 0.27)]
add_tube(bm, uv_layer, hook_pts, 0.012, segs=6, samples=9, mat_idx=1)

# 4. Heavy hemp rope wrapping over the top of the sheave wheel and hanging straight down on both sides
rope_pts = [
    (-0.112, 0.0, 0.00),
    (-0.112, 0.0, cz),
    (-0.080, 0.0, cz + 0.080),
    ( 0.000, 0.0, cz + 0.112),
    ( 0.080, 0.0, cz + 0.080),
    ( 0.112, 0.0, cz),
    ( 0.112, 0.0, 0.00),
]
add_tube(bm, uv_layer, rope_pts, 0.014, segs=8, samples=14, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pulley_block",
        materials=[
            {"name": "tp_pull_wood", "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_pull_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_pull_rope", "rgba": [0.70, 0.58, 0.38, 1.0], "roughness": 0.88, "tint": [0.80, 0.68, 0.46]},
        ],
        donor_map={
            "tp_pull_wood": "wood_dark",
            "tp_pull_iron": "iron_forged",
            "tp_pull_rope": "wicker_woven",
        },
        size_units=56,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
