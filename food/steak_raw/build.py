from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Raw cut of meat: all-red beveled steak edges with a small oval bone cross-section embedded
OUTLINE = [
    (-0.095, -0.025), (-0.065, -0.062), ( 0.015, -0.072), ( 0.088, -0.048),
    ( 0.105,  0.005), ( 0.072,  0.056), ( 0.005,  0.066), (-0.062,  0.052), (-0.098,  0.018),
]
H = 0.026
bot = [bm.verts.new((x, y, 0.0)) for x, y in OUTLINE]
top = [bm.verts.new((x, y, H)) for x, y in OUTLINE]
n = len(OUTLINE)
for k in range(n):
    kn = (k + 1) % n
    f = bm.faces.new((bot[k], bot[kn], top[kn], top[k]))
    f.material_index = 0
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 5.0 + 0.5, lp.vert.co.z * 8.0)
cap_ring(bm, uv_layer, bot, 0, flip=True, uv_scale=4.0)
cap_ring(bm, uv_layer, top, 0, uv_scale=4.0)

# Small round bone cross-section embedded in the steak
add_lathe(bm, uv_layer, [(0.013, -0.001), (0.013, H + 0.001)], segs=10, mat_fn=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="steak_raw",
        materials=[
            {"name": "tp_steak_meat", "rgba": [0.74, 0.18, 0.18, 1.0], "roughness": 0.36},
            {"name": "tp_steak_bone", "rgba": [0.94, 0.90, 0.84, 1.0], "roughness": 0.55},
        ],
        donor_map={
            "tp_steak_meat": ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_steak_bone": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=20,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
