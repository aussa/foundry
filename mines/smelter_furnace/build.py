from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy Goron-Mines style industrial stone & iron ore smelting furnace: massive stepped stone base,
# riveted iron-banded tapered masonry stack, barred iron furnace mouth with glowing molten ore inside, and tall iron exhaust flue
# 1. Heavy stepped stone hearth base (1.40 x 1.30 x 0.44)
add_box(bm, uv_layer, (1.40, 1.30, 0.44), (0.0, 0.0, 0.22), mat_idx=0, bevel=0.018, uv_scale=1.2)
# 2. Main furnace body (1.18 x 1.12 x 1.20, z = 0.44..1.64) + tapered hood (z = 1.64..2.05)
add_box(bm, uv_layer, (1.18, 1.12, 1.20), (0.0, 0.0, 1.04), mat_idx=0, bevel=0.016, uv_scale=1.2)
add_box(bm, uv_layer, (0.86, 0.82, 0.36), (0.0, 0.0, 1.82), mat_idx=1, bevel=0.014, uv_scale=1.5)
# Tall hollow iron exhaust chimney stack (z = 1.98..2.65)
add_hollow_lathe(bm, uv_layer, [(0.24, 1.98), (0.24, 2.58), (0.29, 2.62), (0.29, 2.68)], wall_thickness=0.04, floor_z=2.02, segs=14, mat_idx=1)

# 3. 2 heavy forged iron reinforcement bands wrapping around the stone furnace body
for sz in (0.68, 1.44):
    add_box(bm, uv_layer, (1.24, 1.18, 0.075), (0.0, 0.0, sz), mat_idx=1, uv_scale=2.5)

# 4. Front (-Y) arched iron furnace mouth with glowing molten ore/coals behind vertical iron grate bars
add_box(bm, uv_layer, (0.66, 0.14, 0.54), (0.0, -0.58, 0.72), mat_idx=1, bevel=0.010, uv_scale=2.5)
# Glowing molten ore bed recessed inside the iron frame
add_box(bm, uv_layer, (0.48, 0.06, 0.38), (0.0, -0.63, 0.70), mat_idx=2, uv_scale=3.0)
# 5 heavy vertical iron grate bars across the glowing furnace mouth
for i in range(5):
    gx = -0.20 + i * 0.10
    add_tube(bm, uv_layer, [(gx, -0.67, 0.48), (gx, -0.67, 0.92)], 0.014, segs=6, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="smelter_furnace",
        materials=[
            {"name": "tp_smel_stone", "rgba": [0.36, 0.35, 0.34, 1.0], "roughness": 0.90},
            {"name": "tp_smel_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
            {"name": "tp_smel_lava",  "rgba": [0.96, 0.36, 0.06, 1.0], "roughness": 0.30, "tint": [1.00, 0.42, 0.08]},
        ],
        donor_map={
            "tp_smel_stone": "stone_dark",
            "tp_smel_iron":  "iron_forged",
            "tp_smel_lava":  "ceramic_cream",
        },
        size_units=270,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
