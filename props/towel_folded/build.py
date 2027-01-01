from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Single realistic tri-folded linen towel: 3 thin cloth layers connected by rounded C-bends on alternating ends
# Layer 1 (bottom), Layer 2 (middle), Layer 3 (top) + rounded fold bends on +X and -X
add_box(bm, uv_layer, (0.310, 0.220, 0.011), (0.0, 0.0, 0.006), mat_idx=0, bevel=0.003, uv_scale=2.5)
add_box(bm, uv_layer, (0.310, 0.220, 0.011), (0.0, 0.0, 0.022), mat_idx=0, bevel=0.003, uv_scale=2.5)
add_box(bm, uv_layer, (0.305, 0.220, 0.011), (-0.002, 0.0, 0.038), mat_idx=0, bevel=0.003, uv_scale=2.5)
# Rounded C-bend fold loops connecting bottom->middle on +X and middle->top on -X
add_tube(bm, uv_layer, [(0.155, -0.108, 0.014), (0.155, 0.108, 0.014)], 0.013, segs=8, samples=4, mat_idx=0)
add_tube(bm, uv_layer, [(-0.155, -0.108, 0.030), (-0.155, 0.108, 0.030)], 0.013, segs=8, samples=4, mat_idx=0)
# Subtle blue woven stripe near the top edge
add_box(bm, uv_layer, (0.306, 0.028, 0.003), (-0.002, 0.072, 0.044), mat_idx=1, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="towel_folded",
        materials=[
            {"name": "tp_towel_cream", "rgba": [0.92, 0.89, 0.82, 1.0], "roughness": 0.90, "wrap": "mirror"},
            {"name": "tp_towel_blue",  "rgba": [0.36, 0.50, 0.68, 1.0], "roughness": 0.90, "tint": [0.38, 0.54, 0.74]},
        ],
        donor_map={
            "tp_towel_cream": "ceramic_cream",
            "tp_towel_blue":  "ceramic_cream",
        },
        size_units=33,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
