from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rustic round tavern table: thick beveled circular top, recessed apron, and 4 sturdy splayed legs with cross-braces
TOP_PROF = [
    (0.560, 0.720),
    (0.580, 0.732),
    (0.580, 0.768),
    (0.565, 0.780),
]
t_rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / 22), r * math.sin(2 * math.pi * k / 22), z)) for k in range(22)]
    for r, z in TOP_PROF
]
connect_rings(bm, uv_layer, t_rings, 0, u_fn=3.0)
cap_ring(bm, uv_layer, t_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, t_rings[-1], 0)

# Closed recessed wooden apron under the tabletop
add_lathe(bm, uv_layer, [(0.470, 0.675), (0.470, 0.722)], segs=22, mat_fn=1, u_fn=3.0)

def add_beam(p0, p1, w, mat_idx=1):
    p0, p1 = Vector(p0), Vector(p1)
    tang = (p1 - p0).normalized()
    ref = Vector((0.0, 0.0, 1.0)) if abs(tang.z) < 0.9 else Vector((1.0, 0.0, 0.0))
    u = tang.cross(ref).normalized() * w
    v = tang.cross(u).normalized() * w
    rings = [
        [bm.verts.new(p0 + u + v), bm.verts.new(p0 - u + v), bm.verts.new(p0 - u - v), bm.verts.new(p0 + u - v)],
        [bm.verts.new(p1 + u + v), bm.verts.new(p1 - u + v), bm.verts.new(p1 - u - v), bm.verts.new(p1 + u - v)],
    ]
    connect_rings(bm, uv_layer, rings, mat_idx)
    cap_ring(bm, uv_layer, rings[0], mat_idx, flip=True)
    cap_ring(bm, uv_layer, rings[-1], mat_idx)

# 4 splayed sturdy legs + lower cross-stretcher
mids = []
for i in range(4):
    a = math.radians(i * 90 + 45)
    top = Vector((0.360 * math.cos(a), 0.360 * math.sin(a), 0.720))
    bot = Vector((0.460 * math.cos(a), 0.460 * math.sin(a), 0.000))
    add_beam(bot, top, 0.036, mat_idx=1)
    mids.append(bot.lerp(top, 0.28))

add_beam(mids[0], mids[2], 0.024, mat_idx=1)
add_beam(mids[1], mids[3], 0.024, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="table_round",
        materials=[
            {"name": "tp_table_top",  "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.78},
            {"name": "tp_table_legs", "rgba": [0.40, 0.25, 0.14, 1.0], "roughness": 0.85},
        ],
        donor_map={
            "tp_table_top":  ["/res/Stage/R_SP107/R02_00.arc", "model.bmd", "Z_Wood"],
            "tp_table_legs": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=116,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
