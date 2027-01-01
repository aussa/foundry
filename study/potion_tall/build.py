from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Slender tall glass potion vial with emerald-green alchemical liquid inside (nearly full) and a tapered cork stopper
outer_vial = [
    (0.022, 0.000),
    (0.025, 0.010),
    (0.024, 0.125),
    (0.016, 0.148),
    (0.012, 0.165),
    (0.012, 0.188),
    (0.016, 0.194),
]
add_hollow_lathe(bm, uv_layer, outer_vial, wall_thickness=0.0028, floor_z=0.005, segs=14, mat_fn=0)

# Emerald-teal potion liquid filling up to the shoulder/neck
liq_prof = [
    (0.002, 0.006),
    (0.020, 0.006),
    (0.021, 0.124),
    (0.013, 0.146),
    (0.009, 0.160),
    (0.002, 0.160),
]
add_lathe(bm, uv_layer, liq_prof, segs=14, mat_fn=1)

# Tapered cork stopper inserted snugly into the neck
cork_prof = [
    (0.002, 0.172),
    (0.0085, 0.172),
    (0.0115, 0.214),
    (0.002, 0.214),
]
add_lathe(bm, uv_layer, cork_prof, segs=12, mat_fn=2)

# Small parchment neck label band
label_prof = [(0.0252, 0.058), (0.0252, 0.098)]
add_lathe(bm, uv_layer, label_prof, segs=14, mat_fn=3, cap_bot=False, cap_top=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="potion_tall",
        materials=[
            {"name": "tp_ptall_glass",  "rgba": [0.85, 0.94, 0.92, 0.34], "roughness": 0.08, "alpha": 0.34, "ior": 1.50},
            {"name": "tp_ptall_liquid", "rgba": [0.12, 0.68, 0.42, 1.0],  "roughness": 0.15, "tint": [0.16, 0.82, 0.50]},
            {"name": "tp_ptall_cork",   "rgba": [0.56, 0.38, 0.22, 1.0],  "roughness": 0.86, "tint": [0.68, 0.48, 0.30]},
            {"name": "tp_ptall_label",  "rgba": [0.85, 0.78, 0.64, 1.0],  "roughness": 0.85, "tint": [0.92, 0.86, 0.72]},
        ],
        donor_map={
            "tp_ptall_glass":  "glass_smooth",
            "tp_ptall_liquid": "ceramic_cream",
            "tp_ptall_cork":   "wood_plank",
            "tp_ptall_label":  "ceramic_cream",
        },
        size_units=22,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
