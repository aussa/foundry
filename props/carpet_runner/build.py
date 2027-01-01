from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Long royal hallway carpet runner with twin gold edge stripes
add_box(bm, uv_layer, (2.400, 0.860, 0.012), (0.0, 0.0, 0.006), mat_idx=0, bevel=0.003, uv_scale=1.2)
for sy in (-0.365, 0.365):
    add_box(bm, uv_layer, (2.400, 0.055, 0.004), (0.0, sy, 0.013), mat_idx=1, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="carpet_runner",
        materials=[
            {"name": "tp_crun_body",   "rgba": [0.58, 0.14, 0.18, 1.0], "roughness": 0.88, "tint": [0.66, 0.16, 0.20], "wrap": "repeat"},
            {"name": "tp_crun_border", "rgba": [0.78, 0.60, 0.22, 1.0], "roughness": 0.82, "wrap": "repeat"},
        ],
        donor_map={
            "tp_crun_body":   "ceramic_cream",
            "tp_crun_border": "gold_band",
        },
        size_units=240,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
