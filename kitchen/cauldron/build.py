from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy cast-iron cooking cauldron: genuinely hollow/empty inside down to the bottom,
# with rounded belly, flanged rim, 3 stubby legs, and twin side ring handles.
# Using material 0 for both outer and inner iron walls keeps the closed shell winding strictly positive.
PROFILE = [
    (0.040, 0.060),
    (0.145, 0.072),
    (0.245, 0.125),
    (0.305, 0.220),
    (0.312, 0.320),
    (0.278, 0.415),
    (0.248, 0.468),
    (0.285, 0.482),
    (0.292, 0.500),
    (0.268, 0.504),
    (0.232, 0.478),
    (0.258, 0.405),
    (0.286, 0.315),
    (0.278, 0.220),
    (0.222, 0.135),
    (0.130, 0.092),
]
SEGS = 20
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z in PROFILE
]
connect_rings(bm, uv_layer, rings, 0, u_fn=3.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# 3 stubby tapered legs spaced 120 degrees apart
for leg_i in range(3):
    ang = math.radians(leg_i * 120 + 30)
    cx, cy = 0.175 * math.cos(ang), 0.175 * math.sin(ang)
    leg_prof = [(0.024, 0.000), (0.032, 0.055), (0.044, 0.115)]
    l_rings = [
        [bm.verts.new((cx + r * math.cos(2 * math.pi * k / 8), cy + r * math.sin(2 * math.pi * k / 8), z)) for k in range(8)]
        for r, z in leg_prof
    ]
    connect_rings(bm, uv_layer, l_rings, 0)
    cap_ring(bm, uv_layer, l_rings[0], 0, flip=True)

# Twin side iron ring handles (+X and -X)
for sx in (1.0, -1.0):
    add_box(bm, uv_layer, (0.040, 0.044, 0.040), (sx * 0.302, 0.0, 0.370), mat_idx=0, uv_scale=3.0)
    ring_c = Vector((sx * 0.325, 0.0, 0.325))
    R_ring, r_tube = 0.052, 0.009
    t_rings = []
    for i in range(10):
        a = 2 * math.pi * i / 10
        p = ring_c + Vector((0.0, R_ring * math.cos(a), R_ring * math.sin(a)))
        rad = Vector((0.0, math.cos(a), math.sin(a)))
        nx = Vector((sx, 0.0, 0.0))
        t_rings.append([
            bm.verts.new(p + (rad * math.cos(2 * math.pi * k / 6) + nx * math.sin(2 * math.pi * k / 6)) * r_tube)
            for k in range(6)
        ])
    t_rings.append(t_rings[0])
    connect_rings(bm, uv_layer, t_rings, 0, flip=(sx < 0))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cauldron",
        materials=[
            {"name": "tp_cauldron_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.48, "metallic": 0.82},
        ],
        donor_map={
            "tp_cauldron_iron": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
        },
        size_units=65,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
