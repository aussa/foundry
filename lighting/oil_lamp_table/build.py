from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Classic brass tabletop oil lamp: pedestal foot, bulbous oil reservoir, tapered wick spout, and curved handle
BODY_PROF = [
    (0.044, 0.000, 0),
    (0.046, 0.008, 0),
    (0.032, 0.018, 0),
    (0.018, 0.030, 0),
    (0.052, 0.048, 0),
    (0.064, 0.072, 1),
    (0.056, 0.098, 0),
    (0.030, 0.114, 0),
    (0.022, 0.126, 0),
    (0.028, 0.132, 0),
    (0.016, 0.132, 0),
]
SEGS = 18
b_rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z, _ in BODY_PROF
]
connect_rings(bm, uv_layer, b_rings, mat_fn=lambda i: BODY_PROF[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, b_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, b_rings[-1], 0)

# Tapered pouring/wick spout extending +X
sp_pts = sample_curve([(0.052, 0.0, 0.074), (0.092, 0.0, 0.088), (0.126, 0.0, 0.106)], 7)
sp_r = [0.022, 0.018, 0.015, 0.012, 0.010, 0.009, 0.011]
side = Vector((0.0, 1.0, 0.0))
sp_rings = []
for i, (p, r) in enumerate(zip(sp_pts, sp_r)):
    tang = (sp_pts[1] - sp_pts[0] if i == 0 else (sp_pts[-1] - sp_pts[-2] if i == len(sp_pts) - 1 else sp_pts[i + 1] - sp_pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    sp_rings.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 10) + side * math.sin(2 * math.pi * k / 10)) * r) for k in range(10)])
connect_rings(bm, uv_layer, sp_rings, 0)
cap_ring(bm, uv_layer, sp_rings[-1], 2)

# Curved handle on -X side
h_ctrl = [(-0.048, 0.096), (-0.088, 0.114), (-0.106, 0.092), (-0.094, 0.058), (-0.056, 0.052)]
h_pts = sample_curve([(x, 0.0, z) for x, z in h_ctrl], 10)
h_rings = []
for i, p in enumerate(h_pts):
    tang = (h_pts[1] - h_pts[0] if i == 0 else (h_pts[-1] - h_pts[-2] if i == len(h_pts) - 1 else h_pts[i + 1] - h_pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    h_rings.append([bm.verts.new(p + nrm * (0.0045 * math.cos(2 * math.pi * k / 6)) + side * (0.007 * math.sin(2 * math.pi * k / 6))) for k in range(6)])
connect_rings(bm, uv_layer, h_rings, 0, flip=True)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="oil_lamp_table",
        materials=[
            {"name": "tp_olamp_brass", "rgba": [0.76, 0.56, 0.20, 1.0], "roughness": 0.30, "metallic": 0.85},
            {"name": "tp_olamp_band",  "rgba": [0.58, 0.44, 0.20, 1.0], "roughness": 0.38, "metallic": 0.78},
            {"name": "tp_olamp_wick",  "rgba": [0.14, 0.12, 0.10, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_olamp_brass": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_olamp_band":  ["/res/Object/K_drock00.arc", "k_droprock01.bmd", "E_lv7fuchi_gold"],
            "tp_olamp_wick":  ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=22,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
