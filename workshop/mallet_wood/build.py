from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carpenter's wooden mallet lying flat on a workbench: turned hardwood handle passing through a thick chamfered mallet head
z_mid = 0.036
# Turned wooden handle along Y (-0.18 to +0.14)
add_tube(bm, uv_layer, [(0.0, -0.18, z_mid), (0.0, -0.12, z_mid), (0.0, 0.04, z_mid), (0.0, 0.14, z_mid)], [0.014, 0.017, 0.014, 0.015], segs=10, samples=4, mat_idx=0)
# Thick chamfered wooden mallet head along X (-0.072 to +0.072) at y = 0.095
add_box(bm, uv_layer, (0.144, 0.076, 0.072), (0.0, 0.095, z_mid), mat_idx=1, bevel=0.008, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mallet_wood",
        materials=[
            {"name": "tp_mal_handle", "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.72},
            {"name": "tp_mal_head",   "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.76},
        ],
        donor_map={
            "tp_mal_handle": "wood_plank",
            "tp_mal_head":   "wood_dark",
        },
        size_units=33,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
