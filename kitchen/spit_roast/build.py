from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden/iron campfire roasting spit frame: twin wooden A-frame supports, horizontal iron spit rod with hand crank
for sx in (-0.560, 0.560):
    add_tube(bm, uv_layer, [(sx, -0.240, 0.000), (sx, 0.025, 0.760)], 0.024, segs=8, samples=4, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.240, 0.000), (sx, -0.025, 0.760)], 0.024, segs=8, samples=4, mat_idx=0)

# Horizontal iron roasting spit rod spanning between the A-frames + hand crank on +X
add_tube(bm, uv_layer, [(-0.660, 0.0, 0.620), (0.680, 0.0, 0.620)], 0.012, segs=8, samples=4, mat_idx=1)
add_tube(bm, uv_layer, [(0.680, 0.0, 0.620), (0.680, 0.0, 0.740), (0.790, 0.0, 0.740)], 0.011, segs=6, samples=6, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="spit_roast",
        materials=[
            {"name": "tp_spit_wood", "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.84},
            {"name": "tp_spit_iron", "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.84},
        ],
        donor_map={
            "tp_spit_wood": "wood_dark",
            "tp_spit_iron": "iron_forged",
        },
        size_units=145,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
