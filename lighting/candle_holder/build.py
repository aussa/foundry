from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Brass single-candle chamberstick: saucer dish, central drip cup, finger-loop handle, melted candle + wick
SAUCER_PROF = [
    (0.056, 0.000),
    (0.068, 0.006),
    (0.074, 0.020),
    (0.070, 0.024),
    (0.062, 0.012),
    (0.020, 0.009),
    (0.018, 0.044),
    (0.028, 0.052),
    (0.030, 0.058),
    (0.018, 0.058),
    (0.015, 0.046),
]
SEGS = 16
s_rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z in SAUCER_PROF
]
connect_rings(bm, uv_layer, s_rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, s_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, s_rings[-1], 0)

# Curved brass finger-loop handle on +X side
side = Vector((0.0, 1.0, 0.0))
h_ctrl = [(0.068, 0.014), (0.096, 0.018), (0.102, 0.042), (0.088, 0.056), (0.070, 0.044), (0.066, 0.022)]
pts = sample_curve([(x, 0.0, z) for x, z in h_ctrl], 12)
h_rings = []
for i, p in enumerate(pts):
    tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == len(pts) - 1 else pts[i + 1] - pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    h_rings.append([
        bm.verts.new(p + nrm * (0.0035 * math.cos(2 * math.pi * k / 6)) + side * (0.006 * math.sin(2 * math.pi * k / 6)))
        for k in range(6)
    ])
connect_rings(bm, uv_layer, h_rings, 0)

# Melted wax candle
w_prof = [(0.014, 0.048), (0.0145, 0.095), (0.013, 0.145), (0.011, 0.158), (0.004, 0.155)]
w_rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / 12), r * math.sin(2 * math.pi * k / 12), z)) for k in range(12)]
    for r, z in w_prof
]
connect_rings(bm, uv_layer, w_rings, 1)
cap_ring(bm, uv_layer, w_rings[-1], 1)

# Curved wick
wk = sample_curve([(0.0, 0.0, 0.155), (0.001, 0.0, 0.165), (0.003, 0.001, 0.172)], 4)
wk_rings = [[bm.verts.new(p + Vector((0.0012 * math.cos(2 * math.pi * k / 5), 0.0012 * math.sin(2 * math.pi * k / 5), 0.0))) for k in range(5)] for p in wk]
connect_rings(bm, uv_layer, wk_rings, 2)
cap_ring(bm, uv_layer, wk_rings[-1], 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="candle_holder",
        materials=[
            {"name": "tp_cholder_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.85},
            {"name": "tp_cholder_wax",   "rgba": [0.90, 0.86, 0.78, 1.0], "roughness": 0.55},
            {"name": "tp_cholder_wick",  "rgba": [0.12, 0.10, 0.09, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_cholder_brass": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_cholder_wax":   ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_cholder_wick":  ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=18,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
