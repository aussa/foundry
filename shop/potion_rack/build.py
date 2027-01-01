from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# 2-tier wooden apothecary potion bottle display rack holding 10 randomized translucent glass potion bottles
for sx in (-0.28, 0.28):
    add_box(bm, uv_layer, (0.022, 0.140, 0.360), (sx, 0.0, 0.180), mat_idx=0, uv_scale=2.5)
for sz in (0.020, 0.190):
    add_box(bm, uv_layer, (0.540, 0.130, 0.018), (0.0, 0.0, sz), mat_idx=0, uv_scale=2.5)
    add_box(bm, uv_layer, (0.540, 0.012, 0.022), (0.0, -0.060, sz + 0.018), mat_idx=0, uv_scale=2.5)
add_box(bm, uv_layer, (0.580, 0.024, 0.026), (0.0, 0.056, 0.350), mat_idx=0, uv_scale=2.5)

def place_bottle(bx, by, bz, liq_mat, style=0, scale=1.0):
    def shift(rings):
        for r in rings:
            for v in r:
                v.co.x = v.co.x * scale + bx
                v.co.y = v.co.y * scale + by
                v.co.z = v.co.z * scale + bz
    if style == 1:  # tall slender vial
        prof = [(0.016, 0.000), (0.019, 0.008), (0.019, 0.088), (0.010, 0.105), (0.010, 0.125), (0.013, 0.130)]
        liq = [(0.002, 0.004), (0.015, 0.004), (0.015, 0.080), (0.002, 0.080)]
        cork = [(0.002, 0.118), (0.008, 0.118), (0.010, 0.142), (0.002, 0.142)]
    else:  # round bulb flask
        prof = [(0.022, 0.000), (0.032, 0.022), (0.032, 0.052), (0.012, 0.076), (0.012, 0.098), (0.015, 0.103)]
        liq = [(0.002, 0.004), (0.027, 0.022), (0.027, 0.048), (0.002, 0.048)]
        cork = [(0.002, 0.092), (0.009, 0.092), (0.011, 0.114), (0.002, 0.114)]
    shift(add_hollow_lathe(bm, uv_layer, prof, wall_thickness=0.0025, floor_z=0.004, segs=10, mat_fn=1))
    shift(add_lathe(bm, uv_layer, liq, segs=10, mat_fn=liq_mat))
    shift(add_lathe(bm, uv_layer, cork, segs=8, mat_fn=6))

# Bottom shelf (z = 0.029): 5 bottles with organic clustered X, staggered Y depth, and varied scales
for bx, by, lmat, style, sc in (
    (-0.215, -0.016, 2, 0, 0.96),
    (-0.132,  0.024, 3, 1, 1.05),
    (-0.028, -0.012, 4, 0, 1.02),
    ( 0.098,  0.018, 5, 1, 0.92),
    ( 0.195, -0.014, 2, 1, 1.04),
):
    place_bottle(bx, by, 0.029, lmat, style, sc)

# Top shelf (z = 0.199): 5 bottles with organic clustered X, staggered Y depth, and varied scales
for bx, by, lmat, style, sc in (
    (-0.205,  0.020, 4, 1, 0.95),
    (-0.118, -0.018, 5, 0, 1.04),
    ( 0.015,  0.022, 2, 1, 1.00),
    ( 0.112, -0.015, 3, 0, 0.94),
    ( 0.212,  0.012, 4, 0, 0.88),
):
    place_bottle(bx, by, 0.199, lmat, style, sc)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="potion_rack",
        materials=[
            {"name": "tp_prack_wood",  "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.76},
            {"name": "tp_prack_glass", "rgba": [0.85, 0.94, 0.95, 0.34], "roughness": 0.08, "alpha": 0.34, "ior": 1.50},
            {"name": "tp_prack_red",   "rgba": [0.80, 0.12, 0.16, 1.0], "roughness": 0.15, "tint": [0.90, 0.16, 0.20]},
            {"name": "tp_prack_blue",  "rgba": [0.16, 0.38, 0.85, 1.0], "roughness": 0.15, "tint": [0.20, 0.48, 0.95]},
            {"name": "tp_prack_green", "rgba": [0.16, 0.72, 0.34, 1.0], "roughness": 0.15, "tint": [0.20, 0.85, 0.40]},
            {"name": "tp_prack_amber", "rgba": [0.88, 0.58, 0.12, 1.0], "roughness": 0.15, "tint": [0.95, 0.66, 0.16]},
            {"name": "tp_prack_cork",  "rgba": [0.58, 0.40, 0.24, 1.0], "roughness": 0.86, "tint": [0.68, 0.48, 0.30]},
        ],
        donor_map={
            "tp_prack_wood":  "wood_dark",
            "tp_prack_glass": "glass_smooth",
            "tp_prack_red":   "ceramic_cream",
            "tp_prack_blue":  "ceramic_cream",
            "tp_prack_green": "ceramic_cream",
            "tp_prack_amber": "ceramic_cream",
            "tp_prack_cork":  "wood_plank",
        },
        size_units=58,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
