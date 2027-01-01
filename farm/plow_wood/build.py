from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Fully-joined horse-drawn wooden field plow (every part mortised/bolted together):
# 1. Heavy curved timber draft beam along Y (-0.96 front to +0.34 rear)
add_tube(bm, uv_layer, [(0.0, -0.96, 0.44), (0.0, -0.25, 0.42), (0.0, 0.34, 0.34)], [(0.038, 0.034), (0.042, 0.038), (0.042, 0.038)], segs=6, samples=8, mat_idx=0)

# 2. Front iron hitching clevis bracket & closed hitch ring bolted onto beam front (-Y = -0.96)
add_box(bm, uv_layer, (0.085, 0.09, 0.09), (0.0, -0.94, 0.44), mat_idx=1, bevel=0.006, uv_scale=3.0)
ring_pts = []
for i in range(13):
    a = (i / 12.0) * 2.0 * math.pi
    ring_pts.append((0.0, -1.03 + 0.055 * math.cos(a), 0.44 + 0.042 * math.sin(a)))
add_tube(bm, uv_layer, ring_pts, 0.012, segs=6, samples=12, mat_idx=1)

# 3. Horizontal wooden landside runner resting on the ground (z = 0.045) + two vertical timber standards joining beam to landside
add_box(bm, uv_layer, (0.068, 0.62, 0.075), (0.0, 0.14, 0.045), mat_idx=0, bevel=0.006, uv_scale=2.5)
# Front & rear vertical timber posts firmly connecting draft beam down into the landside runner
add_tube(bm, uv_layer, [(0.0, -0.05, 0.42), (0.0, -0.02, 0.05)], 0.034, segs=6, samples=4, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, 0.28, 0.35), (0.0, 0.34, 0.05)], 0.034, segs=6, samples=4, mat_idx=0)

# 4. Iron coulter knife clamped cleanly onto the draft beam at y = -0.40 and angled down to meet the share tip
add_box(bm, uv_layer, (0.095, 0.08, 0.10), (0.0, -0.40, 0.43), mat_idx=1, bevel=0.005, uv_scale=3.0)  # iron clamp collar
add_tube(bm, uv_layer, [(0.0, -0.40, 0.43), (0.0, -0.35, 0.24), (0.0, -0.28, 0.05)], [(0.010, 0.028), (0.008, 0.032), (0.005, 0.024)], segs=6, samples=4, mat_idx=1)

# 5. Pointed forged-iron plowshare & curved moldboard bolted directly to the landside & front standard
add_tube(bm, uv_layer, [(0.0, -0.28, 0.045), (0.03, -0.04, 0.095), (0.14, 0.24, 0.22)], [(0.012, 0.028), (0.018, 0.115), (0.014, 0.135)], segs=6, samples=6, mat_idx=1)

# 6. Twin curved wooden steering handles firmly anchored into the rear beam & landside + 2 horizontal cross-rungs
for sx in (-1.0, 1.0):
    # Anchor right into the rear standard/landside (x = sx*0.035, y = 0.28, z = 0.16) and pass through beam height
    add_tube(bm, uv_layer, [
        (sx * 0.035, 0.26, 0.14),
        (sx * 0.065, 0.34, 0.34),
        (sx * 0.18, 0.62, 0.62),
        (sx * 0.25, 0.96, 0.88),
    ], [0.028, 0.026, 0.024, 0.022], segs=8, samples=8, mat_idx=0)
# Two wooden crossbars + iron reinforcement strap at beam junction
add_tube(bm, uv_layer, [(-0.14, 0.52, 0.52), (0.14, 0.52, 0.52)], 0.017, segs=6, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-0.21, 0.78, 0.74), (0.21, 0.78, 0.74)], 0.017, segs=6, samples=2, mat_idx=0)
add_box(bm, uv_layer, (0.15, 0.06, 0.08), (0.0, 0.32, 0.34), mat_idx=1, bevel=0.005, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="plow_wood",
        materials=[
            {"name": "tp_plow_wood", "rgba": [0.46, 0.30, 0.17, 1.0], "roughness": 0.82, "tint": [0.46, 0.30, 0.17]},
            {"name": "tp_plow_iron", "rgba": [0.28, 0.29, 0.32, 1.0], "roughness": 0.42, "metallic": 0.88, "tint": [0.28, 0.29, 0.32]},
        ],
        donor_map={
            "tp_plow_wood": "wood_dark",
            "tp_plow_iron": "iron_forged",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
