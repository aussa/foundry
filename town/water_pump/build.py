from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cast-iron village street hand water pump on a stone plinth: flanged cast-iron pump column,
# curved front pouring spout, pivoted iron pump handle, and a small hollow wooden bucket resting beneath the spout
# 1. Square stone base plinth (z = 0..0.14)
add_box(bm, uv_layer, (0.48, 0.64, 0.14), (0.0, -0.06, 0.07), mat_idx=0, bevel=0.014, uv_scale=1.8)

# 2. Flanged cast-iron pump column (z = 0.14..1.04) at y = +0.08
pump_prof = [
    (0.002, 0.14), (0.12, 0.14), (0.11, 0.20), (0.075, 0.26),
    (0.072, 0.66), (0.095, 0.72), (0.095, 0.90), (0.072, 0.96), (0.045, 1.02), (0.002, 1.04),
]
add_lathe(bm, uv_layer, pump_prof, segs=14, mat_idx=1, center=(0.0, 0.08, 0.0))

# 3. Curved cast-iron pouring spout projecting forward (-Y) at z = 0.56
add_tube(bm, uv_layer, [(0.0, 0.02, 0.58), (0.0, -0.14, 0.56), (0.0, -0.22, 0.48)], [0.036, 0.028, 0.022], segs=10, samples=6, mat_idx=1)

# 4. Pivoted iron pump lever handle extending backward (+Y) with counterweight knob
add_tube(bm, uv_layer, [(0.0, 0.14, 0.82), (0.0, 0.34, 0.76), (0.0, 0.52, 0.62)], [0.018, 0.016, 0.014], segs=8, samples=6, mat_idx=1)
add_sphere(bm, uv_layer, (0.0, 0.53, 0.61), 0.028, segs=8, rings=5, mat_idx=1)

# 5. Small hollow wooden bucket resting on the stone plinth directly beneath the spout (y = -0.22, z = 0.14)
add_hollow_lathe(bm, uv_layer, [(0.095, 0.14), (0.125, 0.38)], wall_thickness=0.012, floor_z=0.16, segs=12, mat_idx=2, center=(0.0, -0.22, 0.0))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="water_pump",
        materials=[
            {"name": "tp_wpmp_stone", "rgba": [0.42, 0.41, 0.39, 1.0], "roughness": 0.90},
            {"name": "tp_wpmp_iron",  "rgba": [0.20, 0.21, 0.24, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_wpmp_wood",  "rgba": [0.42, 0.27, 0.15, 1.0], "roughness": 0.80},
        ],
        donor_map={
            "tp_wpmp_stone": "stone_dark",
            "tp_wpmp_iron":  "iron_forged",
            "tp_wpmp_wood":  "wood_plank",
        },
        size_units=106,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
