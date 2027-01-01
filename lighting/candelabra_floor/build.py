from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall standing brass floor candelabra: tiered pedestal base, turned stem, 4 sweeping arms + center cup, 5 wax candles & wicks
STEM = [
    (0.180, 0.000), (0.188, 0.025), (0.140, 0.065), (0.048, 0.120),
    (0.026, 0.420), (0.045, 0.455), (0.024, 0.490), (0.022, 0.920),
    (0.042, 0.955), (0.022, 0.990), (0.020, 1.240), (0.056, 1.265), (0.062, 1.280),
]
add_lathe(bm, uv_layer, STEM, segs=16, mat_fn=0, u_fn=2.0)

def add_cup_candle(cx, cy, cz, h=0.14):
    c_rings = [[bm.verts.new((cx + r * math.cos(2 * math.pi * k / 12), cy + r * math.sin(2 * math.pi * k / 12), cz + z)) for k in range(12)] for r, z in [(0.016, 0.0), (0.052, 0.016), (0.056, 0.026), (0.026, 0.026), (0.022, 0.014)]]
    connect_rings(bm, uv_layer, c_rings, 0)
    cap_ring(bm, uv_layer, c_rings[-1], 0)
    w_rings = [[bm.verts.new((cx + r * math.cos(2 * math.pi * k / 10), cy + r * math.sin(2 * math.pi * k / 10), cz + z)) for k in range(10)] for r, z in [(0.018, 0.016), (0.018, 0.016 + h * 0.7), (0.015, 0.016 + h)]]
    connect_rings(bm, uv_layer, w_rings, 1)
    cap_ring(bm, uv_layer, w_rings[-1], 1)
    add_tube(bm, uv_layer, [(cx, cy, cz + 0.016 + h), (cx + 0.002, cy, cz + 0.032 + h)], 0.0018, segs=4, samples=2, mat_idx=2)

add_cup_candle(0.0, 0.0, 1.265, 0.16)
for i in range(4):
    a = math.radians(i * 90)
    ca, sa = math.cos(a), math.sin(a)
    pts = [(0.020 * ca, 0.020 * sa, 1.050), (0.110 * ca, 0.110 * sa, 1.010), (0.195 * ca, 0.195 * sa, 1.070), (0.210 * ca, 0.210 * sa, 1.180)]
    add_tube(bm, uv_layer, pts, [0.011, 0.009, 0.008, 0.008], segs=6, samples=10, mat_idx=0)
    add_cup_candle(0.210 * ca, 0.210 * sa, 1.175, 0.13)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="candelabra_floor",
        materials=[
            {"name": "tp_cfloor_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
            {"name": "tp_cfloor_wax",   "rgba": [0.92, 0.88, 0.78, 1.0], "roughness": 0.55},
            {"name": "tp_cfloor_wick",  "rgba": [0.12, 0.10, 0.09, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_cfloor_brass": "gold_ornate",
            "tp_cfloor_wax":   "ceramic_cream",
            "tp_cfloor_wick":  "stone_dark",
        },
        size_units=145,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
