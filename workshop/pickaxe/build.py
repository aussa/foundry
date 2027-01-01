from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Mining pickaxe lying flat: sturdy straight wooden handle + curved double-ended forged iron pick head with central eye
z_mid = 0.022
# Wooden handle along Y (-0.42 to +0.36)
add_tube(bm, uv_layer, [(0.0, -0.42, z_mid), (0.0, 0.36, z_mid)], [0.017, 0.019], segs=10, samples=2, mat_idx=0)
# Central forged iron eye collar at y = 0.29
add_box(bm, uv_layer, (0.056, 0.052, 0.044), (0.0, 0.29, z_mid), mat_idx=1, bevel=0.004, uv_scale=4.0)
# Curved double-ended iron pick arms sweeping toward ±X and curving slightly back (-Y)
pick_pts = [
    (-0.24, 0.22, z_mid),
    (-0.12, 0.28, z_mid),
    ( 0.00, 0.30, z_mid),
    ( 0.12, 0.28, z_mid),
    ( 0.24, 0.22, z_mid),
]
add_tube(bm, uv_layer, pick_pts, [0.003, 0.014, 0.020, 0.014, 0.003], segs=6, samples=9, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pickaxe",
        materials=[
            {"name": "tp_pick_wood", "rgba": [0.46, 0.29, 0.15, 1.0], "roughness": 0.76},
            {"name": "tp_pick_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.42, "metallic": 0.88},
        ],
        donor_map={
            "tp_pick_wood": "wood_plank",
            "tp_pick_iron": "iron_forged",
        },
        size_units=80,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
