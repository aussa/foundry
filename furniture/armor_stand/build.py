from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden knight armor mannequin stand: crossed heavy base, central vertical post, wide shoulder crossbar, and helmet finial
add_box(bm, uv_layer, (0.560, 0.100, 0.065), (0.0, 0.0, 0.032), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.100, 0.560, 0.065), (0.0, 0.0, 0.032), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.055), (0.0, 0.0, 1.620)], [0.038, 0.032], segs=12, samples=4, mat_idx=0)
# Wide shoulder crossbar (z = 1.34) + waist brace (z = 0.94) + rounded helmet knob at top
add_box(bm, uv_layer, (0.580, 0.075, 0.075), (0.0, 0.0, 1.340), mat_idx=1, bevel=0.008, uv_scale=2.0)
add_box(bm, uv_layer, (0.340, 0.055, 0.055), (0.0, 0.0, 0.940), mat_idx=1, bevel=0.006, uv_scale=2.0)
add_sphere(bm, uv_layer, (0.0, 0.0, 1.660), 0.075, segs=12, rings=6, scale=(1.0, 1.0, 1.15), mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="armor_stand",
        materials=[
            {"name": "tp_astand_base", "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_astand_wood", "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.76},
        ],
        donor_map={
            "tp_astand_base": "wood_dark",
            "tp_astand_wood": "wood_plank",
        },
        size_units=174,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
