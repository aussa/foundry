from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rolled parchment scroll lying horizontally, hollow ends showing rolled layers, tied with a red ribbon and wax seal
# Main parchment cylinder lying along X, centered at z = 0.028
add_tube(bm, uv_layer, [(-0.145, 0.0, 0.028), (0.145, 0.0, 0.028)], 0.026, segs=14, samples=4, mat_idx=0, cap_start=True, cap_end=True)
# Inner darker spiral rings at both ends (slightly proud) to suggest rolled layers
for sx in (-0.146, 0.146):
    add_tube(bm, uv_layer, [(sx - 0.002, 0.0, 0.028), (sx + 0.002, 0.0, 0.028)], 0.017, segs=10, samples=2, mat_idx=1)
    add_tube(bm, uv_layer, [(sx - 0.003, 0.0, 0.028), (sx + 0.003, 0.0, 0.028)], 0.008, segs=8, samples=2, mat_idx=0)

# Red silk ribbon band wrapped around the middle
add_tube(bm, uv_layer, [(-0.010, 0.0, 0.028), (0.010, 0.0, 0.028)], 0.0285, segs=14, samples=2, mat_idx=2)
# Ribbon tails draping down onto the table
add_tube(bm, uv_layer, [(0.0, 0.026, 0.032), (0.018, 0.042, 0.014), (0.036, 0.056, 0.004)], 0.004, segs=6, samples=6, mat_idx=2)
add_tube(bm, uv_layer, [(0.0, 0.026, 0.032), (-0.016, 0.044, 0.012), (-0.032, 0.058, 0.004)], 0.004, segs=6, samples=6, mat_idx=2)
# Crimson wax seal on top-front of the ribbon
add_sphere(bm, uv_layer, (0.0, 0.018, 0.048), 0.011, segs=10, rings=6, scale=(1.0, 0.5, 1.0), mat_idx=3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="scroll_rolled",
        materials=[
            {"name": "tp_sroll_paper",  "rgba": [0.85, 0.77, 0.62, 1.0], "roughness": 0.85, "tint": [0.92, 0.85, 0.70]},
            {"name": "tp_sroll_inner",  "rgba": [0.58, 0.50, 0.38, 1.0], "roughness": 0.90, "tint": [0.65, 0.56, 0.44]},
            {"name": "tp_sroll_ribbon", "rgba": [0.68, 0.14, 0.14, 1.0], "roughness": 0.65, "tint": [0.80, 0.18, 0.16]},
            {"name": "tp_sroll_wax",    "rgba": [0.58, 0.08, 0.08, 1.0], "roughness": 0.42, "tint": [0.72, 0.12, 0.10]},
        ],
        donor_map={
            "tp_sroll_paper":  "ceramic_cream",
            "tp_sroll_inner":  "ceramic_cream",
            "tp_sroll_ribbon": "ceramic_cream",
            "tp_sroll_wax":    "ceramic_cream",
        },
        size_units=30,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
