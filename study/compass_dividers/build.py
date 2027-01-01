from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Brass drafting compass / dividers lying flat on a desk: circular hinge head, top handle knob, two tapered brass legs with steel points, and a curved locking arc bar
z_mid = 0.008
# Circular hinge joint at (0, 0.095, z_mid)
add_tube(bm, uv_layer, [(0.0, 0.095, z_mid - 0.007), (0.0, 0.095, z_mid + 0.007)], 0.013, segs=12, samples=2, mat_idx=0)
# Top knurled handle stem
add_tube(bm, uv_layer, [(0.0, 0.105, z_mid), (0.0, 0.138, z_mid)], 0.0045, segs=8, samples=2, mat_idx=0)
add_sphere(bm, uv_layer, (0.0, 0.140, z_mid), 0.007, segs=8, rings=5, mat_idx=0)

# Two tapered brass legs splayed at ±18 deg
for side in (-1.0, 1.0):
    leg_pts = [
        (side * 0.006, 0.090, z_mid),
        (side * 0.028, 0.020, z_mid),
        (side * 0.048, -0.055, z_mid),
    ]
    add_tube(bm, uv_layer, leg_pts, [0.007, 0.0055, 0.0038], segs=6, samples=3, mat_idx=0)
    # Sharp steel needle tip
    add_tube(bm, uv_layer, [(side * 0.048, -0.055, z_mid), (side * 0.058, -0.095, z_mid)], [0.0035, 0.0008], segs=6, samples=2, mat_idx=1)

# Curved brass locking arc bar connecting the two legs + thumbscrew
arc_pts = [
    (-0.036, 0.006, z_mid),
    (-0.018, -0.002, z_mid),
    ( 0.000, -0.005, z_mid),
    ( 0.018, -0.002, z_mid),
    ( 0.036, 0.006, z_mid),
]
add_tube(bm, uv_layer, arc_pts, 0.0028, segs=6, samples=8, mat_idx=0)
add_sphere(bm, uv_layer, (0.030, 0.004, z_mid + 0.007), 0.005, segs=8, rings=5, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="compass_dividers",
        materials=[
            {"name": "tp_comp_brass", "rgba": [0.78, 0.60, 0.24, 1.0], "roughness": 0.30, "metallic": 0.88},
            {"name": "tp_comp_steel", "rgba": [0.62, 0.64, 0.68, 1.0], "roughness": 0.28, "metallic": 0.90},
        ],
        donor_map={
            "tp_comp_brass": "gold_band",
            "tp_comp_steel": "iron_forged",
        },
        size_units=24,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
