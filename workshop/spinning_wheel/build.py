from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden yarn spinning wheel: angled timber bench on 3 turned legs, large 8-spoked wooden drive wheel,
# foot treadle, flyer/spindle assembly, and cream wool bundle on the distaff
# 1. Angled bench bed & 3 splayed wooden legs
add_box(bm, uv_layer, (0.68, 0.16, 0.044), (0.0, 0.0, 0.44), mat_idx=0, uv_scale=2.5)
for lx, ly in ((-0.26, -0.14), (-0.26, 0.14), (0.28, 0.0)):
    add_tube(bm, uv_layer, [(lx * 0.85, ly * 0.4, 0.44), (lx, ly, 0.0)], [0.020, 0.015], segs=8, samples=2, mat_idx=0)
# Foot treadle bar connected between the legs + vertical pitman rod up to the wheel hub
add_tube(bm, uv_layer, [(-0.26, -0.14, 0.08), (-0.26, 0.14, 0.08)], 0.012, segs=6, samples=2, mat_idx=0)
add_box(bm, uv_layer, (0.38, 0.09, 0.018), (-0.07, 0.0, 0.08), mat_idx=0, uv_scale=3.0)
add_tube(bm, uv_layer, [(0.11, 0.0, 0.08), (0.16, 0.0, 0.78)], 0.008, segs=5, samples=2, mat_idx=0)

# 2. Upright wheel supports + large 8-spoked drive wheel on the right (x = +0.16, z = 0.78)
wx, wz = 0.16, 0.78
for sy in (-0.065, 0.065):
    add_tube(bm, uv_layer, [(wx, sy, 0.44), (wx, sy, wz + 0.02)], 0.018, segs=6, samples=2, mat_idx=0)
# Wheel hub & outer wooden rim (in XZ plane, rotating around Y)
add_tube(bm, uv_layer, [(wx, -0.075, wz), (wx, 0.075, wz)], 0.024, segs=10, samples=2, mat_idx=0)
rim_pts = [(wx + math.cos(2 * math.pi * i / 20) * 0.27, 0.0, wz + math.sin(2 * math.pi * i / 20) * 0.27) for i in range(21)]
add_tube(bm, uv_layer, rim_pts, 0.016, segs=8, samples=20, mat_idx=0, cap_start=False, cap_end=False)
# 8 spokes connecting hub to rim
for i in range(8):
    a = 2.0 * math.pi * i / 8.0
    add_tube(bm, uv_layer, [(wx, 0.0, wz), (wx + math.cos(a) * 0.265, 0.0, wz + math.sin(a) * 0.265)], 0.008, segs=5, samples=2, mat_idx=0)

# 3. Maiden posts, spindle bobbin & distaff with cream wool bundle on the left (x = -0.24)
add_tube(bm, uv_layer, [(-0.24, 0.0, 0.44), (-0.24, 0.0, 0.78)], 0.018, segs=6, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-0.32, 0.0, 0.74), (-0.16, 0.0, 0.74)], 0.010, segs=6, samples=2, mat_idx=2)
# Cream wool distaff bundle
add_sphere(bm, uv_layer, (-0.24, 0.0, 0.88), 0.075, segs=10, rings=6, scale=(0.85, 0.85, 1.45), mat_idx=1)
# Drive cord loop from wheel to spindle
add_tube(bm, uv_layer, [(wx, 0.0, wz + 0.25), (-0.24, 0.0, 0.76)], 0.004, segs=4, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(wx, 0.0, wz - 0.25), (-0.24, 0.0, 0.72)], 0.004, segs=4, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="spinning_wheel",
        materials=[
            {"name": "tp_spin_wood", "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.72},
            {"name": "tp_spin_wool", "rgba": [0.90, 0.86, 0.76, 1.0], "roughness": 0.92, "tint": [0.95, 0.92, 0.82]},
            {"name": "tp_spin_iron", "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.42, "metallic": 0.86},
        ],
        donor_map={
            "tp_spin_wood": "wood_dark",
            "tp_spin_wool": "ceramic_cream",
            "tp_spin_iron": "iron_forged",
        },
        size_units=106,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
