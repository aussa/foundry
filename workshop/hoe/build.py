from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Farming hoe lying flat: long wooden shaft + forged iron goose-neck collar & angled rectangular weeding blade
z_mid = 0.095
# Long wooden shaft along Y (-0.64 to +0.52)
add_tube(bm, uv_layer, [(0.0, -0.64, z_mid), (0.0, 0.52, z_mid)], 0.015, segs=8, samples=2, mat_idx=0)
# Forged iron collar & curved goose-neck dropping down to the blade
add_tube(bm, uv_layer, [(0.0, 0.46, z_mid), (0.0, 0.54, z_mid), (0.0, 0.56, z_mid - 0.035), (0.0, 0.54, z_mid - 0.085)], [0.018, 0.014, 0.010, 0.008], segs=6, samples=6, mat_idx=1)
# Broad rectangular weeding blade resting on the ground (z = 0.0..0.09)
add_box(bm, uv_layer, (0.155, 0.008, 0.095), (0.0, 0.54, 0.048), mat_idx=1, bevel=0.002, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="hoe",
        materials=[
            {"name": "tp_hoe_wood", "rgba": [0.48, 0.31, 0.16, 1.0], "roughness": 0.76},
            {"name": "tp_hoe_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_hoe_wood": "wood_plank",
            "tp_hoe_iron": "iron_forged",
        },
        size_units=125,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
