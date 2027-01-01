from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden carpenter's cutting trestle / sawhorse: heavy top timber beam supported by 4 splayed A-frame legs with side braces
# Top horizontal beam (0.96w x 0.10d x 0.09h at z = 0.72)
add_box(bm, uv_layer, (0.96, 0.100, 0.090), (0.0, 0.0, 0.725), mat_idx=0, bevel=0.004, uv_scale=2.0)

# 4 splayed A-frame legs at x = ±0.36
for sx in (-0.36, 0.36):
    for sy in (-1.0, 1.0):
        add_tube(bm, uv_layer, [(sx, sy * 0.04, 0.71), (sx * 1.12, sy * 0.28, 0.0)], 0.030, segs=6, samples=2, mat_idx=0)
    # Horizontal A-frame crossbar connecting front & back leg on each end
    add_box(bm, uv_layer, (0.044, 0.36, 0.056), (sx * 1.06, 0.0, 0.28), mat_idx=0, uv_scale=2.5)
# Central longitudinal stretcher bar tying both ends together
add_box(bm, uv_layer, (0.78, 0.052, 0.052), (0.0, 0.0, 0.28), mat_idx=0, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="sawhorse",
        materials=[
            {"name": "tp_shorse_wood", "rgba": [0.46, 0.30, 0.16, 1.0], "roughness": 0.80},
        ],
        donor_map={
            "tp_shorse_wood": "wood_plank",
        },
        size_units=98,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
