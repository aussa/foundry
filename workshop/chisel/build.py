from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wood/stone carving chisel lying flat: turned wooden handle, brass ferrule ring, and flat beveled steel chisel blade
z_mid = 0.014
# Turned wooden handle (y = -0.14 to -0.02)
add_tube(bm, uv_layer, [(0.0, -0.14, z_mid), (0.0, -0.11, z_mid), (0.0, -0.06, z_mid), (0.0, -0.02, z_mid)], [0.011, 0.014, 0.013, 0.010], segs=10, samples=4, mat_idx=0)
# Brass ferrule collar
add_tube(bm, uv_layer, [(0.0, -0.022, z_mid), (0.0, -0.005, z_mid)], 0.0105, segs=10, samples=2, mat_idx=1)
# Tapered flat forged steel chisel blade (y = -0.005 to +0.125)
add_tube(bm, uv_layer, [(0.0, -0.005, z_mid), (0.0, 0.035, z_mid), (0.0, 0.105, z_mid), (0.0, 0.125, z_mid)], [(0.005, 0.006), (0.0035, 0.012), (0.003, 0.014), (0.0008, 0.014)], segs=8, samples=4, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chisel",
        materials=[
            {"name": "tp_chis_wood",  "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.72},
            {"name": "tp_chis_brass", "rgba": [0.78, 0.62, 0.24, 1.0], "roughness": 0.32, "metallic": 0.88},
            {"name": "tp_chis_steel", "rgba": [0.54, 0.56, 0.60, 1.0], "roughness": 0.30, "metallic": 0.90},
        ],
        donor_map={
            "tp_chis_wood":  "wood_plank",
            "tp_chis_brass": "gold_band",
            "tp_chis_steel": "iron_forged",
        },
        size_units=27,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
