from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Usable wooden dish drying rack with solid bottom support slats (plates cannot fall through!),
# rear backrest bar, divider dowels, and 4 concave ceramic plates resting directly on the rack.
from mathutils import Euler

# Bottom longitudinal support rails (plates rest directly on z = 0.024)
for sy in (-0.110, -0.042, 0.042, 0.110):
    add_box(bm, uv_layer, (0.390, 0.020, 0.024), (0.0, sy, 0.012), mat_idx=0, bevel=0.002, uv_scale=2.5)
# End frames + upright rear posts
for sx in (-0.185, 0.185):
    add_box(bm, uv_layer, (0.020, 0.240, 0.024), (sx, 0.0, 0.012), mat_idx=0, bevel=0.002, uv_scale=2.5)
    add_box(bm, uv_layer, (0.020, 0.022, 0.215), (sx, -0.110, 0.108), mat_idx=0, bevel=0.002, uv_scale=2.5)
    add_box(bm, uv_layer, (0.020, 0.022, 0.075), (sx,  0.110, 0.038), mat_idx=0, bevel=0.002, uv_scale=2.5)
# Rear upper rest bar & front lip bar
add_box(bm, uv_layer, (0.390, 0.020, 0.020), (0.0, -0.110, 0.205), mat_idx=0, bevel=0.002, uv_scale=2.5)
add_box(bm, uv_layer, (0.390, 0.016, 0.016), (0.0,  0.110, 0.068), mat_idx=0, bevel=0.002, uv_scale=2.5)

# 5 vertical divider pegs rising from the rear and front rails to separate the 4 plates
for dx in (-0.140, -0.070, 0.000, 0.070, 0.140):
    add_box(bm, uv_layer, (0.010, 0.220, 0.012), (dx, 0.0, 0.028), mat_idx=0, uv_scale=3.0)
    add_tube(bm, uv_layer, [(dx, -0.098, 0.024), (dx, -0.098, 0.195)], 0.005, segs=6, samples=2, mat_idx=0)

# 4 concave ceramic plates (matching plate_ceramic profile, scaled to r=0.102m) resting directly on the bottom slats (min_z = 0.024)
# and tilted slightly back (-8 deg) so they lean naturally against the rear rest bar!
plate_outer = [(0.062, 0.000), (0.090, 0.008), (0.102, 0.018), (0.100, 0.020)]
plate_inner = [(0.094, 0.020), (0.084, 0.012), (0.058, 0.008)]
plate_prof = plate_outer + plate_inner
rot_p = Euler((0.0, math.radians(90.0), math.radians(-8.0)), "XYZ").to_matrix()

for px in (-0.105, -0.035, 0.035, 0.105):
    # Center of plate sits at z = 0.024 + 0.102 = 0.126 so its bottom edge touches the support slats at z = 0.024!
    center = Vector((px - 0.008, -0.012, 0.126))
    p_rings = []
    for r, pz in plate_prof:
        ring = []
        for k in range(18):
            a = 2 * math.pi * k / 18
            local = Vector((r * math.cos(a), r * math.sin(a), pz))
            ring.append(bm.verts.new(center + rot_p @ local))
        p_rings.append(ring)
    connect_rings(bm, uv_layer, p_rings, 1, u_fn=2.0)
    cap_ring(bm, uv_layer, p_rings[0], 1, flip=True)
    cap_ring(bm, uv_layer, p_rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="dish_rack",
        materials=[
            {"name": "tp_drack_wood",  "rgba": [0.50, 0.32, 0.16, 1.0], "roughness": 0.80},
            {"name": "tp_drack_plate", "rgba": [0.92, 0.90, 0.84, 1.0], "roughness": 0.26},
        ],
        donor_map={
            "tp_drack_wood":  "wood_dark",
            "tp_drack_plate": "ceramic_cream",
        },
        size_units=39,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
