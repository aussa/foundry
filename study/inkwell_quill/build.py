from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Glass inkwell bottle with dark ink inside, brass collar rim, and a curved white-feather quill resting in the neck
# Hollow glass bottle body
outer_bottle = [
    (0.032, 0.000),
    (0.036, 0.008),
    (0.036, 0.044),
    (0.022, 0.060),
    (0.014, 0.068),
    (0.014, 0.082),
    (0.017, 0.086),
]
add_hollow_lathe(bm, uv_layer, outer_bottle, wall_thickness=0.0035, floor_z=0.005, segs=12, mat_fn=0)

# Dark indigo-black ink pool inside the bottle
ink_prof = [(0.002, 0.006), (0.030, 0.006), (0.031, 0.040), (0.026, 0.044), (0.002, 0.044)]
add_lathe(bm, uv_layer, ink_prof, segs=12, mat_fn=1)

# Brass collar around the neck
collar_prof = [(0.014, 0.066), (0.018, 0.068), (0.018, 0.080), (0.014, 0.082)]
add_lathe(bm, uv_layer, collar_prof, segs=12, mat_fn=2)

# Curved quill shaft resting inside the inkwell bottom and emerging at an angle
quill_pts = [
    (-0.006, 0.0, 0.010),
    ( 0.005, 0.0, 0.082),
    ( 0.032, 0.0, 0.145),
    ( 0.072, 0.0, 0.205),
    ( 0.115, 0.0, 0.245),
]
add_tube(bm, uv_layer, quill_pts, [0.0022, 0.0028, 0.0026, 0.0018, 0.0010], segs=6, samples=5, mat_idx=3)

# Feather vane (2 gently curved blades flanking the upper quill shaft)
for side in (-1.0, 1.0):
    vane_pts = [
        (0.028 + side * 0.002, side * 0.004, 0.138),
        (0.056 + side * 0.004, side * 0.014, 0.180),
        (0.090 + side * 0.003, side * 0.011, 0.222),
        (0.114, 0.0, 0.245),
    ]
    add_tube(bm, uv_layer, vane_pts, [0.002, 0.010, 0.008, 0.002], segs=5, samples=4, mat_idx=4)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="inkwell_quill",
        materials=[
            {"name": "tp_ink_glass",   "rgba": [0.85, 0.92, 0.90, 0.35], "roughness": 0.10, "alpha": 0.35, "ior": 1.50},
            {"name": "tp_ink_liquid",  "rgba": [0.08, 0.08, 0.16, 1.0],  "roughness": 0.15, "tint": [0.10, 0.10, 0.22]},
            {"name": "tp_ink_brass",   "rgba": [0.76, 0.60, 0.24, 1.0],  "roughness": 0.32, "metallic": 0.85},
            {"name": "tp_ink_shaft",   "rgba": [0.90, 0.86, 0.76, 1.0],  "roughness": 0.60, "tint": [0.94, 0.90, 0.82]},
            {"name": "tp_ink_feather", "rgba": [0.92, 0.90, 0.86, 1.0],  "roughness": 0.78, "tint": [0.96, 0.95, 0.92]},
        ],
        donor_map={
            "tp_ink_glass":   "glass_smooth",
            "tp_ink_liquid":  "ceramic_cream",
            "tp_ink_brass":   "gold_band",
            "tp_ink_shaft":   "ceramic_cream",
            "tp_ink_feather": "ceramic_cream",
        },
        size_units=25,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
