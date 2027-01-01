from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Lattice-crust fruit pie in a fluted metal baking tin
# Metal pie tin
TIN_PROF = [(0.095, 0.000), (0.116, 0.036), (0.128, 0.040), (0.126, 0.044), (0.112, 0.040)]
add_lathe(bm, uv_layer, TIN_PROF, segs=22, mat_fn=0, u_fn=2.0)

# Crimped golden pastry crust rim + berry filling surface
CRUST_PROF = [(0.114, 0.040), (0.124, 0.048), (0.116, 0.056), (0.102, 0.048)]
SEGS = 22
c_rings = []
for r, z in CRUST_PROF:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        crimp = 0.003 * math.sin(11 * a) if z > 0.044 else 0.0
        ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z + crimp)))
    c_rings.append(ring)
connect_rings(bm, uv_layer, c_rings, 1, u_fn=3.0)
cap_ring(bm, uv_layer, c_rings[-1], 2)

# Lattice crust strips criss-crossing over the filling
for off in (-0.052, 0.0, 0.052):
    span = 2.0 * math.sqrt(max(0.001, 0.104 ** 2 - off ** 2))
    add_box(bm, uv_layer, (span, 0.014, 0.007), (0.0, off, 0.051), mat_idx=1, bevel=0.002, uv_scale=4.0)
    add_box(bm, uv_layer, (0.014, span, 0.007), (off, 0.0, 0.054), mat_idx=1, bevel=0.002, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pie",
        materials=[
            {"name": "tp_pie_tin",     "rgba": [0.46, 0.48, 0.50, 1.0], "roughness": 0.35, "metallic": 0.85},
            {"name": "tp_pie_crust",   "rgba": [0.80, 0.54, 0.22, 1.0], "roughness": 0.78},
            {"name": "tp_pie_filling", "rgba": [0.68, 0.14, 0.18, 1.0], "roughness": 0.36},
        ],
        donor_map={
            "tp_pie_tin":     ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
            "tp_pie_crust":   ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
            "tp_pie_filling": ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
        },
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
