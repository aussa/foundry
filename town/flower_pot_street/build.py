from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Large carved octagonal stone street flower planter urn filled with dark soil, lush green shrub foliage, and colorful red/yellow blossoms
# 1. Hollow carved octagonal stone planter urn (z = 0..0.56)
urn_outer = [(0.34, 0.0), (0.32, 0.12), (0.24, 0.18), (0.40, 0.48), (0.44, 0.56)]
add_hollow_lathe(bm, uv_layer, urn_outer, wall_thickness=0.055, floor_z=0.14, segs=8, mat_idx=0)
# Dark soil mound inside the planter (z = 0.48)
add_lathe(bm, uv_layer, [(0.002, 0.44), (0.34, 0.44), (0.28, 0.52), (0.002, 0.54)], segs=10, mat_idx=1)

# 2. Lush layered green foliage bush cluster + 9 bright red & yellow flower blossoms
foliage = [
    ( 0.00,  0.00, 0.68, 0.22), (-0.16, -0.10, 0.62, 0.16), ( 0.16, -0.12, 0.62, 0.16),
    (-0.14,  0.14, 0.64, 0.17), ( 0.15,  0.13, 0.63, 0.16), ( 0.00,  0.00, 0.80, 0.15),
]
for fx, fy, fz, fr in foliage:
    add_sphere(bm, uv_layer, (fx, fy, fz), fr, segs=8, rings=5, scale=(1.1, 1.0, 0.85), mat_idx=2)

flowers = [
    (-0.18, -0.16, 0.72, 3), ( 0.18, -0.16, 0.70, 4), ( 0.00, -0.20, 0.74, 3),
    (-0.16,  0.18, 0.74, 4), ( 0.16,  0.18, 0.72, 3), ( 0.02,  0.04, 0.90, 4),
    (-0.08, -0.04, 0.86, 3), ( 0.10, -0.02, 0.84, 3),
]
for bx, by, bz, bmat in flowers:
    add_sphere(bm, uv_layer, (bx, by, bz), 0.042, segs=7, rings=4, mat_idx=bmat)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="flower_pot_street",
        materials=[
            {"name": "tp_fpst_stone",  "rgba": [0.44, 0.43, 0.41, 1.0], "roughness": 0.88},
            {"name": "tp_fpst_soil",   "rgba": [0.22, 0.15, 0.10, 1.0], "roughness": 0.95, "tint": [0.30, 0.22, 0.15]},
            {"name": "tp_fpst_leaf",   "rgba": [0.20, 0.46, 0.18, 1.0], "roughness": 0.80, "tint": [0.26, 0.56, 0.22]},
            {"name": "tp_fpst_red",    "rgba": [0.82, 0.18, 0.18, 1.0], "roughness": 0.65, "tint": [0.92, 0.22, 0.22]},
            {"name": "tp_fpst_yellow", "rgba": [0.92, 0.76, 0.16, 1.0], "roughness": 0.65, "tint": [0.98, 0.84, 0.20]},
        ],
        donor_map={
            "tp_fpst_stone":  "stone_dark",
            "tp_fpst_soil":   "wood_dark",
            "tp_fpst_leaf":   "foliage_green",
            "tp_fpst_red":    "ceramic_cream",
            "tp_fpst_yellow": "ceramic_cream",
        },
        size_units=95,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
