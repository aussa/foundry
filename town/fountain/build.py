from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tiered carved Hyrule Castle Town plaza stone fountain: wide hollow octagonal stone basin filled with translucent blue-teal water,
# carved central stone column with 2 tiered overflowing water bowls, and a top spire finial
# 1. Wide hollow octagonal stone basin (r = 1.25, z = 0..0.52)
basin_outer = [(1.25, 0.0), (1.22, 0.44), (1.30, 0.48), (1.30, 0.54)]
add_hollow_lathe(bm, uv_layer, basin_outer, wall_thickness=0.14, floor_z=0.12, segs=8, mat_idx=0)
# Translucent blue-teal water surface inside the main basin (z = 0.42)
add_lathe(bm, uv_layer, [(0.002, 0.40), (1.10, 0.40), (1.10, 0.43), (0.002, 0.43)], segs=8, mat_idx=1)

# 2. Central carved stone pedestal column (z = 0.12..2.15)
col_prof = [
    (0.002, 0.12), (0.38, 0.12), (0.34, 0.30), (0.24, 0.48),
    (0.20, 1.05), (0.28, 1.15), (0.16, 1.25), (0.14, 1.72),
    (0.18, 1.82), (0.08, 1.98), (0.002, 2.18),
]
add_lathe(bm, uv_layer, col_prof, segs=12, mat_idx=0)

# 3. Lower & upper hollow tiered stone water bowls (z = 1.08 and z = 1.70)
add_hollow_lathe(bm, uv_layer, [(0.24, 1.04), (0.58, 1.14), (0.64, 1.24)], wall_thickness=0.055, floor_z=1.10, segs=14, mat_idx=0)
add_lathe(bm, uv_layer, [(0.002, 1.19), (0.54, 1.19), (0.54, 1.21), (0.002, 1.21)], segs=14, mat_idx=1)
add_hollow_lathe(bm, uv_layer, [(0.14, 1.66), (0.34, 1.74), (0.38, 1.82)], wall_thickness=0.040, floor_z=1.70, segs=14, mat_idx=0)
add_lathe(bm, uv_layer, [(0.002, 1.78), (0.30, 1.78), (0.30, 1.80), (0.002, 1.80)], segs=14, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="fountain",
        materials=[
            {"name": "tp_fnt_stone", "rgba": [0.46, 0.45, 0.43, 1.0], "roughness": 0.86},
            {"name": "tp_fnt_water", "rgba": [0.22, 0.62, 0.78, 0.68], "roughness": 0.06, "alpha": 0.68, "ior": 1.33, "tint": [0.26, 0.72, 0.88]},
        ],
        donor_map={
            "tp_fnt_stone": "stone_dark",
            "tp_fnt_water": "glass_smooth",
        },
        size_units=260,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
