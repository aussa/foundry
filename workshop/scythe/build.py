from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Curved grain scythe lying flat: long S-curved wooden snath with 2 side grip nibs + long sweeping curved steel crescent blade
z_mid = 0.022
# S-curved wooden snath along Y (-0.72 to +0.62)
snath_pts = [
    (-0.04, -0.72, z_mid),
    ( 0.03, -0.28, z_mid),
    (-0.03,  0.18, z_mid),
    ( 0.00,  0.62, z_mid),
]
add_tube(bm, uv_layer, snath_pts, 0.016, segs=8, samples=10, mat_idx=0)
# 2 wooden side grip nibs along the snath
add_tube(bm, uv_layer, [(0.02, -0.26, z_mid), (0.14, -0.28, z_mid + 0.02)], 0.012, segs=6, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-0.02, 0.16, z_mid), (-0.14, 0.14, z_mid + 0.02)], 0.012, segs=6, samples=2, mat_idx=0)

# Iron mounting tang collar at top of snath (0, 0.62)
add_tube(bm, uv_layer, [(0.0, 0.58, z_mid), (0.0, 0.65, z_mid)], 0.020, segs=8, samples=2, mat_idx=1)

# Long sweeping curved steel crescent blade curving from (0, 0.62) out to (+0.58, 0.34)
blade_pts = [
    (0.00, 0.62, z_mid),
    (0.20, 0.63, z_mid),
    (0.42, 0.54, z_mid),
    (0.58, 0.36, z_mid),
]
add_tube(bm, uv_layer, blade_pts, [(0.003, 0.036), (0.003, 0.040), (0.0025, 0.028), (0.0012, 0.004)], segs=6, samples=10, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="scythe",
        materials=[
            {"name": "tp_scythe_wood",  "rgba": [0.46, 0.29, 0.15, 1.0], "roughness": 0.76},
            {"name": "tp_scythe_steel", "rgba": [0.54, 0.56, 0.60, 1.0], "roughness": 0.30, "metallic": 0.90},
        ],
        donor_map={
            "tp_scythe_wood":  "wood_plank",
            "tp_scythe_steel": "iron_forged",
        },
        size_units=142,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
