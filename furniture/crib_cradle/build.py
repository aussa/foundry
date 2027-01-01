from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden rocking baby cradle: twin curved rockers, slatted crib basket, soft mattress & blanket
for sy in (-0.42, 0.42):
    r_pts = [(x, sy, 0.022 + 0.12 * (x / 0.34) ** 2) for x in (-0.32, -0.16, 0.0, 0.16, 0.32)]
    add_tube(bm, uv_layer, r_pts, (0.016, 0.022), segs=6, samples=9, mat_idx=0)
    # Head & foot end panels
    add_box(bm, uv_layer, (0.480, 0.028, 0.420), (0.0, sy, 0.300), mat_idx=0, bevel=0.006, uv_scale=2.0)

# Cradle floor + slatted side rails (+X and -X)
add_box(bm, uv_layer, (0.480, 0.840, 0.026), (0.0, 0.0, 0.115), mat_idx=0, uv_scale=2.0)
for sx in (-0.230, 0.230):
    add_box(bm, uv_layer, (0.028, 0.860, 0.032), (sx, 0.0, 0.460), mat_idx=0, bevel=0.004, uv_scale=2.0)
    for ry in (-0.30, -0.18, -0.06, 0.06, 0.18, 0.30):
        add_tube(bm, uv_layer, [(sx, ry, 0.125), (sx, ry, 0.455)], 0.009, segs=6, samples=2, mat_idx=0)

# Soft mattress & pastel blanket inside
add_box(bm, uv_layer, (0.430, 0.780, 0.075), (0.0, 0.00, 0.165), mat_idx=1, bevel=0.016, uv_scale=2.0)
add_box(bm, uv_layer, (0.435, 0.520, 0.082), (0.0, -0.12, 0.175), mat_idx=2, bevel=0.018, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="crib_cradle",
        materials=[
            {"name": "tp_crib_wood",    "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.78},
            {"name": "tp_crib_linen",   "rgba": [0.94, 0.92, 0.86, 1.0], "roughness": 0.90},
            {"name": "tp_crib_blanket", "rgba": [0.68, 0.78, 0.88, 1.0], "roughness": 0.90, "tint": [0.70, 0.80, 0.92]},
        ],
        donor_map={
            "tp_crib_wood":    "wood_plank",
            "tp_crib_linen":   "ceramic_cream",
            "tp_crib_blanket": "ceramic_cream",
        },
        size_units=88,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
