from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden single-wheel farm wheelbarrow: 2 long wooden chassis shafts/handles, single spoked iron-rimmed front wheel,
# genuinely hollow sloped wooden tray, and 2 rear resting legs touching the ground
# 1. Single front spoked iron-rimmed wheel at (0, -0.52, 0.20)
wy, wz = -0.52, 0.20
add_tube(bm, uv_layer, [(-0.08, wy, wz), (0.08, wy, wz)], 0.018, segs=8, samples=2, mat_idx=1)
rim_pts = [(0.0, wy + math.cos(2 * math.pi * i / 16) * 0.18, wz + math.sin(2 * math.pi * i / 16) * 0.18) for i in range(17)]
add_tube(bm, uv_layer, rim_pts, 0.020, segs=6, samples=16, mat_idx=1, cap_start=False, cap_end=False)
for i in range(6):
    a = 2.0 * math.pi * i / 6.0
    add_tube(bm, uv_layer, [(0.0, wy, wz), (0.0, wy + math.cos(a) * 0.175, wz + math.sin(a) * 0.175)], 0.010, segs=5, samples=2, mat_idx=0)

# 2. 2 long wooden push handles/chassis rails running from wheel axle (-0.52) to rear grips (+0.74)
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.07, -0.52, 0.20), (sx * 0.22, 0.22, 0.34), (sx * 0.26, 0.74, 0.44)], 0.022, segs=6, samples=4, mat_idx=0)
    # Rear resting leg dropping from rail (y = 0.24) down to ground z = 0
    add_tube(bm, uv_layer, [(sx * 0.22, 0.24, 0.34), (sx * 0.24, 0.24, 0.0)], 0.022, segs=6, samples=2, mat_idx=0)

# 3. Genuinely hollow wooden cargo tray resting on the chassis rails (y = -0.34..+0.32, z = 0.32..0.60)
add_box(bm, uv_layer, (0.48, 0.66, 0.035), (0.0, -0.02, 0.34), mat_idx=0, uv_scale=2.0)
for sx in (-0.23, 0.23):
    add_box(bm, uv_layer, (0.032, 0.68, 0.26), (sx, -0.02, 0.48), mat_idx=0, uv_scale=2.0)
for sy in (-0.35, 0.31):
    add_box(bm, uv_layer, (0.49, 0.032, 0.26), (0.0, sy, 0.48), mat_idx=0, uv_scale=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wheelbarrow",
        materials=[
            {"name": "tp_wbar_wood", "rgba": [0.44, 0.28, 0.15, 1.0], "roughness": 0.80},
            {"name": "tp_wbar_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_wbar_wood": "wood_plank",
            "tp_wbar_iron": "iron_forged",
        },
        size_units=146,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
