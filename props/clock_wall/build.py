from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed wooden wall pendulum clock: carved case with pediment & finials, brass bezel, 12 hour markers, hands & pendulum
add_box(bm, uv_layer, (0.280, 0.115, 0.560), (0.0, 0.0, 0.280), mat_idx=0, bevel=0.008, uv_scale=2.0)
# Stepped pediment crown + 2 turned top finials + base plinth
add_box(bm, uv_layer, (0.330, 0.145, 0.042), (0.0, 0.0, 0.578), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.220, 0.130, 0.036), (0.0, 0.0, 0.614), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.320, 0.140, 0.040), (0.0, 0.0, 0.020), mat_idx=0, bevel=0.006, uv_scale=2.0)
for sx in (-0.135, 0.135):
    add_sphere(bm, uv_layer, (sx, 0.0, 0.618), 0.018, segs=8, rings=4, mat_idx=2)

# Circular cream clock face with raised brass bezel on -Y front (z = 0.425)
d_front = [bm.verts.new((0.104 * math.cos(2 * math.pi * k / 20), -0.064, 0.425 + 0.104 * math.sin(2 * math.pi * k / 20))) for k in range(20)]
d_back  = [bm.verts.new((0.104 * math.cos(2 * math.pi * k / 20), -0.056, 0.425 + 0.104 * math.sin(2 * math.pi * k / 20))) for k in range(20)]
connect_rings(bm, uv_layer, [d_back, d_front], 2)
cap_ring(bm, uv_layer, d_front, 1, flip=True)
# 12 brass hour tick marks around the dial
for h in range(12):
    a = 2 * math.pi * h / 12.0
    add_box(bm, uv_layer, (0.006, 0.004, 0.012), (0.084 * math.cos(a), -0.067, 0.425 + 0.084 * math.sin(a)), mat_idx=2)
# Clock hands & center pin
add_box(bm, uv_layer, (0.007, 0.005, 0.066), (0.000, -0.069, 0.452), mat_idx=3)
add_box(bm, uv_layer, (0.050, 0.005, 0.007), (0.022, -0.069, 0.425), mat_idx=3)

# Brass pendulum rod & bob hanging in the lower front section
add_tube(bm, uv_layer, [(0.0, -0.064, 0.305), (0.0, -0.064, 0.118)], 0.004, segs=6, samples=2, mat_idx=2)
add_sphere(bm, uv_layer, (0.0, -0.064, 0.110), 0.032, segs=12, rings=5, scale=(1.0, 0.32, 1.0), mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="clock_wall",
        materials=[
            {"name": "tp_clock_wood",  "rgba": [0.42, 0.24, 0.12, 1.0], "roughness": 0.76},
            {"name": "tp_clock_face",  "rgba": [0.94, 0.90, 0.80, 1.0], "roughness": 0.50},
            {"name": "tp_clock_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
            {"name": "tp_clock_hands", "rgba": [0.14, 0.14, 0.16, 1.0], "roughness": 0.40, "metallic": 0.85},
        ],
        donor_map={
            "tp_clock_wood":  "wood_dark",
            "tp_clock_face":  "ceramic_cream",
            "tp_clock_brass": "gold_ornate",
            "tp_clock_hands": "iron_forged",
        },
        size_units=64,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
