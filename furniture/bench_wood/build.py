from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Long rustic wooden tavern bench: thick beveled plank seat, twin trestle legs, and central stretcher beam
add_box(bm, uv_layer, (1.500, 0.360, 0.052), (0.0, 0.0, 0.435), mat_idx=0, bevel=0.007, uv_scale=1.6)
for sx in (-0.560, 0.560):
    add_box(bm, uv_layer, (0.065, 0.320, 0.415), (sx, 0.0, 0.208), mat_idx=1, bevel=0.005, uv_scale=1.8)
    add_box(bm, uv_layer, (0.110, 0.380, 0.055), (sx, 0.0, 0.028), mat_idx=1, bevel=0.005, uv_scale=1.8)
add_box(bm, uv_layer, (1.160, 0.055, 0.075), (0.0, 0.0, 0.165), mat_idx=1, bevel=0.004, uv_scale=1.8)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bench_wood",
        materials=[
            {"name": "tp_bench_top",  "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.78},
            {"name": "tp_bench_legs", "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.84},
        ],
        donor_map={
            "tp_bench_top":  "wood_plank",
            "tp_bench_legs": "wood_dark",
        },
        size_units=150,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
