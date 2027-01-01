from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Plump ripe red tomato with subtle lobes, green star calyx, and short stem
PROFILE = [
    (0.005, 0.002), (0.022, 0.000), (0.042, 0.010), (0.050, 0.030),
    (0.048, 0.052), (0.036, 0.068), (0.016, 0.072), (0.005, 0.066),
]
SEGS = 20
rings = []
for r, z in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        lobe = 1.0 + 0.035 * math.cos(5 * a)
        ring.append(bm.verts.new((r * lobe * math.cos(a), r * lobe * math.sin(a), z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Short green stem + 5-pointed calyx star
add_lathe(bm, uv_layer, [(0.004, 0.066), (0.003, 0.084)], segs=6, mat_fn=1)
for i in range(5):
    a = math.radians(i * 72)
    rad = Vector((math.cos(a), math.sin(a), 0.0))
    tan = Vector((-math.sin(a), math.cos(a), 0.0))
    p0 = Vector((0.0, 0.0, 0.072))
    mid = p0 + rad * 0.014 + Vector((0.0, 0.0, 0.003))
    tip = p0 + rad * 0.028 - Vector((0.0, 0.0, 0.003))
    add_card(bm, uv_layer, p0, mid + tan * 0.005, tip, mid - tan * 0.005, 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="tomato",
        materials=[
            {"name": "tp_tomato_skin",  "rgba": [0.86, 0.16, 0.12, 1.0], "roughness": 0.34},
            {"name": "tp_tomato_calyx", "rgba": [0.22, 0.48, 0.18, 1.0], "roughness": 0.72},
        ],
        donor_map={
            "tp_tomato_skin":  ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_tomato_calyx": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_Leaf"],
        },
        size_units=10,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
