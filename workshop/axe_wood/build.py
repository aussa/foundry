from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Woodcutter's felling axe lying flat: gently S-curved hickory handle + forged iron axe head with flared cutting bit & poll
z_mid = 0.018
# Gently curved wooden handle along Y (-0.38 to +0.34)
handle_pts = [
    ( 0.012, -0.38, z_mid),
    ( 0.004, -0.18, z_mid),
    (-0.006,  0.08, z_mid),
    ( 0.000,  0.34, z_mid),
]
add_tube(bm, uv_layer, handle_pts, [(0.014, 0.020), (0.013, 0.017), (0.014, 0.018), (0.015, 0.020)], segs=10, samples=8, mat_idx=0)

# Forged iron axe head mounted at y = 0.27, blade flaring toward +X
add_tube(bm, uv_layer, [(-0.042, 0.27, z_mid), (0.015, 0.27, z_mid), (0.095, 0.27, z_mid), (0.125, 0.27, z_mid)], [(0.018, 0.032), (0.020, 0.036), (0.008, 0.056), (0.0015, 0.064)], segs=8, samples=4, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="axe_wood",
        materials=[
            {"name": "tp_axe_wood", "rgba": [0.52, 0.34, 0.18, 1.0], "roughness": 0.74},
            {"name": "tp_axe_iron", "rgba": [0.28, 0.30, 0.33, 1.0], "roughness": 0.38, "metallic": 0.88},
        ],
        donor_map={
            "tp_axe_wood": "wood_plank",
            "tp_axe_iron": "iron_forged",
        },
        size_units=75,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
