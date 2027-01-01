from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate framed rectangular wall mirror: beveled gilded wooden frame + glossy reflective glass pane
# Backing & mirror glass
add_box(bm, uv_layer, (0.520, 0.022, 0.740), (0.0, 0.000, 0.370), mat_idx=0, bevel=0.003, uv_scale=2.0)
add_box(bm, uv_layer, (0.420, 0.012, 0.640), (0.0, -0.012, 0.370), mat_idx=1, uv_scale=2.0)
# 4 raised ornate frame moldings around the mirror
add_box(bm, uv_layer, (0.560, 0.036, 0.055), (0.0, -0.012, 0.715), mat_idx=2, bevel=0.006, uv_scale=2.5)
add_box(bm, uv_layer, (0.560, 0.036, 0.055), (0.0, -0.012, 0.025), mat_idx=2, bevel=0.006, uv_scale=2.5)
add_box(bm, uv_layer, (0.055, 0.036, 0.740), (-0.252, -0.012, 0.370), mat_idx=2, bevel=0.006, uv_scale=2.5)
add_box(bm, uv_layer, (0.055, 0.036, 0.740), ( 0.252, -0.012, 0.370), mat_idx=2, bevel=0.006, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mirror_wall",
        materials=[
            {"name": "tp_mwall_back",  "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.84},
            {"name": "tp_mwall_glass", "rgba": [0.88, 0.92, 0.95, 1.0], "roughness": 0.02, "metallic": 1.00, "tint": [0.92, 0.95, 0.98]},
            {"name": "tp_mwall_frame", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.32, "metallic": 0.82},
        ],
        donor_map={
            "tp_mwall_back":  "wood_dark",
            "tp_mwall_glass": "ceramic_cream",
            "tp_mwall_frame": "gold_ornate",
        },
        size_units=74,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
