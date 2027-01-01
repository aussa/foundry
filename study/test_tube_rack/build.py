from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden alchemist's test tube rack holding 5 translucent glass vials with varied colored liquids and cork stoppers
# Bottom base plank (z=0..0.016)
add_box(bm, uv_layer, (0.280, 0.072, 0.016), (0.0, 0.0, 0.008), mat_idx=0, uv_scale=3.0)
# Left & right vertical end posts
for sx in (-0.128, 0.128):
    add_box(bm, uv_layer, (0.016, 0.066, 0.115), (sx, 0.0, 0.073), mat_idx=0, uv_scale=3.0)
# Upper rail split into front & back bars with cross dividers so tubes pass cleanly through square slots
for sy in (-0.022, 0.022):
    add_box(bm, uv_layer, (0.244, 0.014, 0.014), (0.0, sy, 0.112), mat_idx=0, uv_scale=3.0)
for sx in (-0.072, -0.024, 0.024, 0.072):
    add_box(bm, uv_layer, (0.010, 0.032, 0.014), (sx, 0.0, 0.112), mat_idx=0, uv_scale=3.0)

# 5 translucent glass test tubes resting directly on the base plank (z=0.016) with different colored liquids & levels
tubes = [
    (-0.096, 0.120, 2),  # red
    (-0.048, 0.095, 3),  # blue
    ( 0.000, 0.132, 4),  # green
    ( 0.048, 0.080, 5),  # amber
    ( 0.096, 0.110, 2),  # red
]
for tx, liq_h, lmat in tubes:
    # Hollow glass test tube resting on base plank z=0.016
    tube_prof = [
        (0.008, 0.016),
        (0.013, 0.024),
        (0.013, 0.165),
        (0.016, 0.170),
    ]
    add_hollow_lathe(bm, uv_layer, tube_prof, wall_thickness=0.002, floor_z=0.020, segs=10, mat_idx=1, center=(tx, 0.0, 0.0))
    # Colored liquid inside
    liq_prof = [
        (0.002, 0.021),
        (0.010, 0.025),
        (0.010, liq_h),
        (0.002, liq_h),
    ]
    add_lathe(bm, uv_layer, liq_prof, segs=10, mat_idx=lmat, center=(tx, 0.0, 0.0))
    # Small cork stopper
    cork_prof = [(0.002, 0.156), (0.009, 0.156), (0.011, 0.184), (0.002, 0.184)]
    add_lathe(bm, uv_layer, cork_prof, segs=8, mat_idx=6, center=(tx, 0.0, 0.0))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="test_tube_rack",
        materials=[
            {"name": "tp_ttr_wood",  "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.76},
            {"name": "tp_ttr_glass", "rgba": [0.85, 0.94, 0.96, 0.34], "roughness": 0.08, "alpha": 0.34, "ior": 1.50},
            {"name": "tp_ttr_red",   "rgba": [0.78, 0.14, 0.16, 1.0], "roughness": 0.15, "tint": [0.88, 0.18, 0.20]},
            {"name": "tp_ttr_blue",  "rgba": [0.16, 0.38, 0.82, 1.0], "roughness": 0.15, "tint": [0.20, 0.46, 0.92]},
            {"name": "tp_ttr_green", "rgba": [0.16, 0.70, 0.32, 1.0], "roughness": 0.15, "tint": [0.20, 0.82, 0.38]},
            {"name": "tp_ttr_amber", "rgba": [0.86, 0.56, 0.12, 1.0], "roughness": 0.15, "tint": [0.94, 0.64, 0.16]},
            {"name": "tp_ttr_cork",  "rgba": [0.58, 0.40, 0.24, 1.0], "roughness": 0.86, "tint": [0.68, 0.48, 0.30]},
        ],
        donor_map={
            "tp_ttr_wood":  "wood_dark",
            "tp_ttr_glass": "glass_smooth",
            "tp_ttr_red":   "ceramic_cream",
            "tp_ttr_blue":  "ceramic_cream",
            "tp_ttr_green": "ceramic_cream",
            "tp_ttr_amber": "ceramic_cream",
            "tp_ttr_cork":  "wood_plank",
        },
        size_units=28,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
