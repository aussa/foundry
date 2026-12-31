from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Central ornate turned brass stem + pedestal base
STEM_PROF = [
    (0.068, 0.000), (0.072, 0.010), (0.056, 0.022), (0.026, 0.036),
    (0.014, 0.080), (0.024, 0.095), (0.013, 0.112), (0.011, 0.185),
    (0.022, 0.200), (0.012, 0.215), (0.012, 0.260), (0.036, 0.272),
    (0.040, 0.282), (0.022, 0.282), (0.018, 0.272),
]
SEGS = 16
s_rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z in STEM_PROF
]
connect_rings(bm, uv_layer, s_rings, 0)
cap_ring(bm, uv_layer, s_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, s_rings[-1], 0)

def add_cup_and_candle(cx, cy, cz, h_candle=0.095):
    cup_prof = [(0.010, 0.0), (0.034, 0.012), (0.038, 0.022), (0.020, 0.022), (0.016, 0.012)]
    c_rings = [
        [bm.verts.new((cx + r * math.cos(2 * math.pi * k / 12), cy + r * math.sin(2 * math.pi * k / 12), cz + z)) for k in range(12)]
        for r, z in cup_prof
    ]
    connect_rings(bm, uv_layer, c_rings, 0)
    cap_ring(bm, uv_layer, c_rings[-1], 0)

    # Tapered wax candle
    w_prof = [(0.013, 0.014), (0.013, 0.014 + h_candle * 0.7), (0.011, 0.014 + h_candle), (0.004, 0.014 + h_candle + 0.004)]
    w_rings = [
        [bm.verts.new((cx + r * math.cos(2 * math.pi * k / 10), cy + r * math.sin(2 * math.pi * k / 10), cz + z)) for k in range(10)]
        for r, z in w_prof
    ]
    connect_rings(bm, uv_layer, w_rings, 1)
    cap_ring(bm, uv_layer, w_rings[-1], 1)

    # Small curved candle wick
    z0 = cz + 0.014 + h_candle
    wk = sample_curve([(cx, cy, z0), (cx + 0.001, cy, z0 + 0.008), (cx + 0.003, cy + 0.001, z0 + 0.015)], 4)
    wk_rings = [[bm.verts.new(p + Vector((0.0012 * math.cos(2 * math.pi * k / 5), 0.0012 * math.sin(2 * math.pi * k / 5), 0.0))) for k in range(5)] for p in wk]
    connect_rings(bm, uv_layer, wk_rings, 2)
    cap_ring(bm, uv_layer, wk_rings[-1], 2)

# Center candle
add_cup_and_candle(0.0, 0.0, 0.268, 0.105)

# Two sweeping S-curve side arms (+X and -X)
side = Vector((0.0, 1.0, 0.0))
arm_ctrl = [(0.010, 0.195), (0.055, 0.172), (0.105, 0.198), (0.122, 0.238), (0.118, 0.258)]
for sx in (1.0, -1.0):
    pts = sample_curve([(sx * x, 0.0, z) for x, z in arm_ctrl], 12)
    a_rings = []
    for i, p in enumerate(pts):
        tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == len(pts) - 1 else pts[i + 1] - pts[i - 1])).normalized()
        nrm = tang.cross(side).normalized()
        r = 0.0075 if i < 3 else 0.0055
        a_rings.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 8) + side * math.sin(2 * math.pi * k / 8)) * r) for k in range(8)])
    connect_rings(bm, uv_layer, a_rings, 0, flip=(sx < 0))
    add_cup_and_candle(sx * 0.118, 0.0, 0.252, 0.088)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="candelabra",
        materials=[
            {"name": "tp_candelabra_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.85},
            {"name": "tp_candelabra_wax",   "rgba": [0.90, 0.86, 0.78, 1.0], "roughness": 0.55},
            {"name": "tp_candelabra_wick",  "rgba": [0.12, 0.10, 0.09, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_candelabra_brass": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_candelabra_wax":   ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_candelabra_wick":  ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=38,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
