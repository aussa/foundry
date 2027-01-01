from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
PROFILE = [
    (0.088, 0.000, 2, 0.000), (0.094, 0.012, 2, 0.000), (0.086, 0.024, 0, 0.000),
    (0.068, 0.036, 0, 0.000), (0.056, 0.056, 2, 0.000), (0.062, 0.064, 2, 0.000),
    (0.058, 0.072, 0, 0.000), (0.082, 0.105, 0, 0.003), (0.114, 0.155, 0, 0.005),
    (0.134, 0.210, 0, 0.005), (0.138, 0.252, 2, 0.002), (0.143, 0.260, 2, 0.000),
    (0.138, 0.268, 1, 0.000), (0.136, 0.292, 1, 0.000), (0.128, 0.316, 2, 0.000),
    (0.131, 0.324, 2, 0.000), (0.118, 0.332, 0, 0.000), (0.092, 0.356, 0, 0.000),
    (0.068, 0.382, 2, 0.000), (0.073, 0.390, 2, 0.000), (0.066, 0.398, 0, 0.000),
    (0.068, 0.428, 0, 0.000), (0.082, 0.452, 2, 0.000), (0.102, 0.468, 2, 0.000),
    (0.106, 0.478, 2, 0.000), (0.096, 0.480, 2, 0.000), (0.084, 0.468, 0, 0.000),
    (0.056, 0.430, 0, 0.000), (0.056, 0.382, 0, 0.000), (0.092, 0.290, 0, 0.000),
    (0.094, 0.210, 0, 0.000), (0.072, 0.120, 0, 0.000), (0.046, 0.055, 0, 0.000),
]

SEGS, FLUTES = 24, 12
rings = [
    [
        bm.verts.new(((r + flute * math.cos(FLUTES * (2 * math.pi * k / SEGS))) * math.cos(2 * math.pi * k / SEGS),
                      (r + flute * math.cos(FLUTES * (2 * math.pi * k / SEGS))) * math.sin(2 * math.pi * k / SEGS),
                      z))
        for k in range(SEGS)
    ]
    for r, z, _, flute in PROFILE
]

n_seg = len(PROFILE) - 1
connect_rings(
    bm, uv_layer, rings,
    mat_fn=lambda i: PROFILE[i][2],
    u_fn=lambda i, m: 4.0 if m == 1 else 2.0,
    v_fn=lambda i, m: (0.15, 0.85) if m == 1 else (2.0 * i / n_seg, 2.0 * (i + 1) / n_seg),
)
cap_ring(bm, uv_layer, rings[0], 2, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

side = Vector((0.0, 1.0, 0.0))
ctrl = [(0.126, 0.256), (0.168, 0.278), (0.186, 0.326), (0.172, 0.382), (0.144, 0.422), (0.106, 0.432), (0.068, 0.414)]
for sign_x in (1.0, -1.0):
    pts = sample_curve([(sign_x * x, 0.0, z) for x, z in ctrl], 14)
    h_rings = []
    for i, p in enumerate(pts):
        tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == len(pts) - 1 else pts[i + 1] - pts[i - 1])).normalized()
        norm = tang.cross(side).normalized()
        rx, ry = (0.013, 0.016) if (i == 0 or i == len(pts) - 1) else (0.009, 0.011)
        h_rings.append([
            bm.verts.new(p + norm * (rx * math.cos(2 * math.pi * k / 8)) + side * (ry * math.sin(2 * math.pi * k / 8)))
            for k in range(8)
        ])
    connect_rings(bm, uv_layer, h_rings, 2, flip=(sign_x < 0))

for ang_deg in (0, 90, 180, 270):
    ang = math.radians(ang_deg)
    nrm, u_ax, v_ax = Vector((math.cos(ang), math.sin(ang), 0.0)), Vector((-math.sin(ang), math.cos(ang), 0.0)), Vector((0.0, 0.0, 1.0))
    center = Vector((0.138 * math.cos(ang), 0.138 * math.sin(ang), 0.292))
    ring = [bm.verts.new(center + (u_ax * math.cos(2 * math.pi * k / 8) + v_ax * math.sin(2 * math.pi * k / 8)) * 0.016) for k in range(8)]
    tip = bm.verts.new(center + nrm * 0.008)
    for k in range(8):
        f = bm.faces.new((ring[k], ring[(k + 1) % 8], tip))
        f.material_index = 2
        f.smooth = True
        for lp in f.loops:
            lp[uv_layer].uv = (0.5, 0.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="vase",
        materials=[
            {"name": "tp_vase_body",   "rgba": [0.82, 0.72, 0.62, 1.0], "roughness": 0.50},
            {"name": "tp_vase_band",   "rgba": [0.55, 0.50, 0.36, 1.0], "roughness": 0.45},
            {"name": "tp_vase_gold",   "rgba": [0.75, 0.58, 0.18, 1.0], "roughness": 0.30, "metallic": 0.75},
            {"name": "tp_vase_inside", "rgba": [0.18, 0.18, 0.19, 1.0], "roughness": 0.80},
        ],
        donor_map={
            "tp_vase_body":   ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_vase_band":   ["/res/Object/K_drock00.arc", "k_droprock01.bmd", "E_lv7fuchi_gold"],
            "tp_vase_gold":   ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_vase_inside": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=48,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
