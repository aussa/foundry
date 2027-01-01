from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Compact 3x2 slatted wooden tabletop wine rack with gravity-settled, randomized horizontal translucent wine bottles
w_rack = 0.40
d_rack = 0.24
h_rack = 0.28
for sx in (-w_rack * 0.5, w_rack * 0.5):
    for sy in (-d_rack * 0.5, d_rack * 0.5):
        add_box(bm, uv_layer, (0.020, 0.020, h_rack), (sx, sy, h_rack * 0.5), mat_idx=0, uv_scale=3.0)
for sz in (0.020, 0.145, 0.268):
    for sy in (-d_rack * 0.5, d_rack * 0.5):
        add_box(bm, uv_layer, (w_rack + 0.02, 0.018, 0.016), (0.0, sy, sz), mat_idx=0, uv_scale=3.0)
    for sx in (-w_rack * 0.5, w_rack * 0.5):
        add_box(bm, uv_layer, (0.018, d_rack, 0.016), (sx, 0.0, sz), mat_idx=0, uv_scale=3.0)

for sx in (-0.065, 0.065):
    for sy in (-d_rack * 0.5, d_rack * 0.5):
        add_box(bm, uv_layer, (0.012, 0.014, h_rack - 0.02), (sx, sy, h_rack * 0.5), mat_idx=0, uv_scale=3.0)

# Gravity-settled horizontal wine bottle resting firmly on top of the front & back crossbars (top surface = z_shelf + 0.008)
# Front neck (r=0.014) rests slightly lower than rear body (r=0.035) under gravity!
def add_horiz_wine(bx, z_shelf, jy, jx, yaw_deg):
    z_bar_top = z_shelf + 0.008
    z_rear = z_bar_top + 0.035   # body rests on rear bar
    z_front = z_bar_top + 0.026  # shoulder/neck dips slightly forward under gravity onto front bar!
    y0 = 0.125 + jy
    yaw = math.radians(yaw_deg)
    ca, sa = math.cos(yaw), math.sin(yaw)

    def rot_pt(dy, z):
        wx = bx + jx - dy * sa
        wy = y0 + dy * ca
        return (wx, wy, z)

    # Outer glass shell
    pts = [
        rot_pt( 0.00, z_rear),
        rot_pt(-0.16, z_rear * 0.4 + z_front * 0.6),
        rot_pt(-0.21, z_front),
        rot_pt(-0.27, z_front - 0.003),
    ]
    add_tube(bm, uv_layer, pts, [0.035, 0.035, 0.014, 0.013], segs=10, samples=4, mat_idx=1)
    # Nearly-full dark purple wine inside (extending up into the shoulder/neck!)
    wpts = [
        rot_pt(-0.006, z_rear),
        rot_pt(-0.158, z_rear * 0.4 + z_front * 0.6),
        rot_pt(-0.205, z_front),
        rot_pt(-0.248, z_front - 0.002),
    ]
    add_tube(bm, uv_layer, wpts, [0.031, 0.031, 0.011, 0.009], segs=10, samples=4, mat_idx=2)
    # Cork stopper
    add_tube(bm, uv_layer, [rot_pt(-0.258, z_front - 0.003), rot_pt(-0.282, z_front - 0.004)], 0.010, segs=8, samples=2, mat_idx=3)

# 5 bottles across the 6 slots (leaving 1 slot open + randomized depth, lateral shift & slight yaw)
slots = [
    (-0.132, 0.020,  0.016,  0.010,  3.5),
    ( 0.000, 0.020, -0.012, -0.008, -4.0),
    ( 0.132, 0.020,  0.008,  0.009,  2.5),
    (-0.132, 0.145, -0.010, -0.009, -3.0),
    ( 0.132, 0.145,  0.014, -0.006,  4.5),
]
for bx, zs, jy, jx, ydeg in slots:
    add_horiz_wine(bx, zs, jy, jx, ydeg)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wine_rack",
        materials=[
            {"name": "tp_wrack_wood",  "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.76},
            {"name": "tp_wrack_glass", "rgba": [0.22, 0.42, 0.24, 0.36], "roughness": 0.08, "alpha": 0.36, "ior": 1.52, "tint": [0.30, 0.55, 0.32]},
            {"name": "tp_wrack_wine",  "rgba": [0.24, 0.05, 0.12, 1.0], "roughness": 0.15, "tint": [0.32, 0.07, 0.16]},
            {"name": "tp_wrack_cork",  "rgba": [0.58, 0.40, 0.24, 1.0], "roughness": 0.86, "tint": [0.68, 0.48, 0.30]},
        ],
        donor_map={
            "tp_wrack_wood":  "wood_dark",
            "tp_wrack_glass": "glass_smooth",
            "tp_wrack_wine":  "ceramic_cream",
            "tp_wrack_cork":  "wood_plank",
        },
        size_units=42,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
