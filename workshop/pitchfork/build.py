from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Farm hay pitchfork lying flat: long wooden shaft + forged iron socket, crossbar, and 4 gently curved tapered iron tines
z_mid = 0.020
# Long wooden shaft along Y (-0.68 to +0.34)
add_tube(bm, uv_layer, [(0.0, -0.68, z_mid), (0.0, 0.34, z_mid)], 0.016, segs=8, samples=2, mat_idx=0)
# Forged iron socket + curved shoulder crossbar
add_tube(bm, uv_layer, [(0.0, 0.28, z_mid), (0.0, 0.38, z_mid)], 0.019, segs=8, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(-0.12, 0.42, z_mid), (0.0, 0.38, z_mid), (0.12, 0.42, z_mid)], 0.010, segs=6, samples=5, mat_idx=1)
# 4 gently curved tapered iron tines
for tx in (-0.12, -0.04, 0.04, 0.12):
    y0 = 0.42 if abs(tx) > 0.08 else 0.39
    add_tube(bm, uv_layer, [(tx, y0, z_mid), (tx, 0.56, z_mid + 0.012), (tx, 0.72, z_mid + 0.042)], [0.0065, 0.0048, 0.0018], segs=6, samples=5, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pitchfork",
        materials=[
            {"name": "tp_pfork_wood", "rgba": [0.48, 0.31, 0.16, 1.0], "roughness": 0.76},
            {"name": "tp_pfork_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.42, "metallic": 0.88},
        ],
        donor_map={
            "tp_pfork_wood": "wood_plank",
            "tp_pfork_iron": "iron_forged",
        },
        size_units=142,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
