from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heraldic knight kite shield standing upright: gently curved face, beveled steel rim, and central brass boss
# Kite outline in (X, Z) from bottom tip up to rounded top
OUTLINE = [
    ( 0.000, 0.000),
    ( 0.095, 0.160),
    ( 0.185, 0.360),
    ( 0.245, 0.560),
    ( 0.255, 0.720),
    ( 0.190, 0.825),
    ( 0.085, 0.870),
    ( 0.000, 0.880),
    (-0.085, 0.870),
    (-0.190, 0.825),
    (-0.255, 0.720),
    (-0.245, 0.560),
    (-0.185, 0.360),
    (-0.095, 0.160),
]

def curve_y(x):
    # Gentle cylindrical curve across width
    return -0.055 * (x / 0.255) ** 2

front_outer = [bm.verts.new((x, curve_y(x) + 0.018, z)) for x, z in OUTLINE]
back_outer  = [bm.verts.new((x, curve_y(x) - 0.016, z)) for x, z in OUTLINE]
front_inner = [bm.verts.new((x * 0.84, curve_y(x * 0.84) + 0.022, 0.060 + (z - 0.060) * 0.90)) for x, z in OUTLINE]

n = len(OUTLINE)
# Steel rim edge (back to front outer)
for k in range(n):
    kn = (k + 1) % n
    f = bm.faces.new((back_outer[k], back_outer[kn], front_outer[kn], front_outer[k]))
    f.material_index = 1
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 2.0 + 0.5, lp.vert.co.z * 2.0)

# Beveled steel border on front face
for k in range(n):
    kn = (k + 1) % n
    f = bm.faces.new((front_outer[k], front_outer[kn], front_inner[kn], front_inner[k]))
    f.material_index = 1
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 2.0 + 0.5, lp.vert.co.z * 2.0)

# Inner painted heraldic field & wooden back
cap_ring(bm, uv_layer, front_inner, 0, uv_scale=1.6)
cap_ring(bm, uv_layer, back_outer, 0, flip=True, uv_scale=1.6)

# Central raised brass boss on the front face
boss_c = Vector((0.0, 0.024, 0.560))
b_prof = [(0.058, 0.000), (0.048, 0.018), (0.024, 0.034), (0.004, 0.040)]
b_rings = [
    [bm.verts.new(boss_c + Vector((r * math.cos(2 * math.pi * k / 12), dy, r * math.sin(2 * math.pi * k / 12)))) for k in range(12)]
    for r, dy in b_prof
]
connect_rings(bm, uv_layer, b_rings, 2, flip=True)
cap_ring(bm, uv_layer, b_rings[-1], 2, flip=True)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="shield_kite",
        materials=[
            {"name": "tp_shield_field", "rgba": [0.58, 0.14, 0.14, 1.0], "roughness": 0.52},
            {"name": "tp_shield_steel", "rgba": [0.42, 0.44, 0.48, 1.0], "roughness": 0.34, "metallic": 0.85},
            {"name": "tp_shield_boss",  "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.88},
        ],
        donor_map={
            "tp_shield_field": ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_shield_steel": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
            "tp_shield_boss":  ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
        },
        size_units=88,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
