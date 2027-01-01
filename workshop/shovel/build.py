from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Iron-blade digging spade / shovel lying flat: wooden shaft with D-grip top handle + forged iron socket and broad tapered spade blade
z_mid = 0.020
# Long wooden shaft along Y (-0.52 to +0.24)
add_tube(bm, uv_layer, [(0.0, -0.52, z_mid), (0.0, 0.24, z_mid)], 0.016, segs=8, samples=2, mat_idx=0)
# Wooden D-grip handle at the top end (-Y)
add_tube(bm, uv_layer, [(-0.055, -0.52, z_mid), (-0.055, -0.60, z_mid), (0.055, -0.60, z_mid), (0.055, -0.52, z_mid)], 0.012, segs=6, samples=8, mat_idx=0)
add_tube(bm, uv_layer, [(-0.055, -0.52, z_mid), (0.055, -0.52, z_mid)], 0.013, segs=6, samples=2, mat_idx=0)

# Forged iron socket & broad tapered pointed spade blade (+Y = 0.18 to 0.54)
add_tube(bm, uv_layer, [(0.0, 0.18, z_mid), (0.0, 0.28, z_mid)], [0.019, 0.020], segs=8, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, 0.27, z_mid), (0.0, 0.34, z_mid - 0.004), (0.0, 0.48, z_mid - 0.006), (0.0, 0.56, z_mid - 0.006)], [(0.008, 0.095), (0.005, 0.105), (0.004, 0.082), (0.002, 0.012)], segs=8, samples=4, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="shovel",
        materials=[
            {"name": "tp_shov_wood", "rgba": [0.48, 0.31, 0.16, 1.0], "roughness": 0.76},
            {"name": "tp_shov_iron", "rgba": [0.26, 0.28, 0.30, 1.0], "roughness": 0.42, "metallic": 0.88},
        ],
        donor_map={
            "tp_shov_wood": "wood_plank",
            "tp_shov_iron": "iron_forged",
        },
        size_units=118,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
