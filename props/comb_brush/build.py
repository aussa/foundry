from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved wooden hair comb lying flat along X with curved spine and 24 fine tapered teeth
add_tube(bm, uv_layer, [(-0.082, 0.016, 0.004), (0.0, 0.022, 0.004), (0.082, 0.016, 0.004)], (0.0045, 0.007), segs=6, samples=8, mat_idx=0)
for i in range(24):
    tx = -0.074 + i * 0.0064
    add_box(bm, uv_layer, (0.0024, 0.036, 0.004), (tx, -0.002, 0.003), mat_idx=0, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="comb_brush",
        materials=[
            {"name": "tp_comb_wood", "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.70},
        ],
        donor_map={"tp_comb_wood": "wood_plank"},
        size_units=17,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
