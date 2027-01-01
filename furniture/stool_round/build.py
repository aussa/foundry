from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rustic three-legged wooden tavern stool: thick beveled round seat, 3 splayed turned legs, and 3 stretcher rungs
SEAT_PROF = [
    (0.158, 0.440),
    (0.172, 0.448),
    (0.175, 0.472),
    (0.168, 0.484),
    (0.155, 0.488),
]
s_rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / 18), r * math.sin(2 * math.pi * k / 18), z)) for k in range(18)]
    for r, z in SEAT_PROF
]
connect_rings(bm, uv_layer, s_rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, s_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, s_rings[-1], 0)

def add_strut(p0, p1, r0, r1, segs=8, mat_idx=1):
    p0, p1 = Vector(p0), Vector(p1)
    tang = (p1 - p0).normalized()
    ref = Vector((0.0, 0.0, 1.0)) if abs(tang.z) < 0.9 else Vector((1.0, 0.0, 0.0))
    u = tang.cross(ref).normalized()
    v = tang.cross(u).normalized()
    rings = [
        [bm.verts.new(p0 + (u * math.cos(2 * math.pi * k / segs) + v * math.sin(2 * math.pi * k / segs)) * r0) for k in range(segs)],
        [bm.verts.new(p1 + (u * math.cos(2 * math.pi * k / segs) + v * math.sin(2 * math.pi * k / segs)) * r1) for k in range(segs)],
    ]
    connect_rings(bm, uv_layer, rings, mat_idx)
    cap_ring(bm, uv_layer, rings[0], mat_idx, flip=True)
    cap_ring(bm, uv_layer, rings[-1], mat_idx)

leg_bots = []
leg_mids = []
for i in range(3):
    a = math.radians(i * 120 + 30)
    top = Vector((0.105 * math.cos(a), 0.105 * math.sin(a), 0.448))
    bot = Vector((0.175 * math.cos(a), 0.175 * math.sin(a), 0.000))
    add_strut(bot, top, 0.018, 0.024, segs=8, mat_idx=1)
    leg_bots.append(bot)
    leg_mids.append(bot.lerp(top, 0.34))

# 3 horizontal stretcher rungs connecting the splayed legs
for i in range(3):
    add_strut(leg_mids[i], leg_mids[(i + 1) % 3], 0.011, 0.011, segs=6, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="stool_round",
        materials=[
            {"name": "tp_stool_seat", "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.78},
            {"name": "tp_stool_legs", "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.84},
        ],
        donor_map={
            "tp_stool_seat": ["/res/Stage/R_SP107/R02_00.arc", "model.bmd", "Z_Wood"],
            "tp_stool_legs": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=49,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
