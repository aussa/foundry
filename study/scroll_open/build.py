from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Clean unrolled blank parchment scroll with curled rolled ends on turned wooden dowels
# Flat parchment body resting on table (z=0.002 to 0.006)
add_box(bm, uv_layer, (0.340, 0.240, 0.004), (0.0, 0.0, 0.004), mat_idx=0, uv_scale=3.0)

# Rolled parchment ends on left & right (x = -0.175, +0.175)
for sx in (-0.175, 0.175):
    add_tube(bm, uv_layer, [(sx, -0.122, 0.018), (sx, 0.122, 0.018)], 0.017, segs=12, samples=3, mat_idx=0)
    # Wooden dowel rod sticking out both ends with turned knobs
    add_tube(bm, uv_layer, [(sx, -0.148, 0.018), (sx, 0.148, 0.018)], 0.007, segs=8, samples=3, mat_idx=1)
    for sy in (-0.150, 0.150):
        add_sphere(bm, uv_layer, (sx, sy, 0.018), 0.011, segs=8, rings=5, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="scroll_open",
        materials=[
            {"name": "tp_sopen_paper", "rgba": [0.85, 0.77, 0.62, 1.0], "roughness": 0.85, "tint": [0.92, 0.85, 0.70]},
            {"name": "tp_sopen_wood",  "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.75},
        ],
        donor_map={
            "tp_sopen_paper": "ceramic_cream",
            "tp_sopen_wood":  "wood_dark",
        },
        size_units=38,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
