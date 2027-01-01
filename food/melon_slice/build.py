from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cut watermelon wedge resting on its curved green rind: outer green rind, juicy red flesh, and abundant dark seeds
import random
rng = random.Random(7)

R_OUT = 0.135
R_IN = 0.118
W = 0.032
SEGS = 14

outer_l, outer_r = [], []
inner_l, inner_r = [], []
for k in range(SEGS + 1):
    a = math.radians(-75.0 + 150.0 * k / SEGS)
    x_o, z_o = R_OUT * math.sin(a), R_OUT * (1.0 - math.cos(a))
    x_i, z_i = R_IN * math.sin(a), R_OUT - R_IN * math.cos(a)
    outer_l.append(bm.verts.new((x_o, -W, z_o)))
    outer_r.append(bm.verts.new((x_o,  W, z_o)))
    inner_l.append(bm.verts.new((x_i, -W * 0.92, z_i)))
    inner_r.append(bm.verts.new((x_i,  W * 0.92, z_i)))

apex_l = bm.verts.new((0.0, -W * 0.35, R_OUT * 0.85))
apex_r = bm.verts.new((0.0,  W * 0.35, R_OUT * 0.85))

def quad(verts, mat_idx, smooth=False):
    f = bm.faces.new(verts)
    f.material_index = mat_idx
    f.smooth = smooth
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 4.0 + 0.5, lp.vert.co.z * 4.0 + 0.5)

for k in range(SEGS):
    quad((outer_l[k], outer_l[k + 1], outer_r[k + 1], outer_r[k]), 0, smooth=True)
    quad((outer_l[k], inner_l[k], inner_l[k + 1], outer_l[k + 1]), 0)
    quad((outer_r[k + 1], inner_r[k + 1], inner_r[k], outer_r[k]), 0)
    f1 = bm.faces.new((inner_l[k], apex_l, inner_l[k + 1]))
    f1.material_index = 1
    for lp in f1.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 4.0 + 0.5, lp.vert.co.z * 4.0 + 0.5)
    f2 = bm.faces.new((inner_r[k + 1], apex_r, inner_r[k]))
    f2.material_index = 1
    for lp in f2.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 4.0 + 0.5, lp.vert.co.z * 4.0 + 0.5)

quad((outer_l[0], outer_r[0], inner_r[0], inner_l[0]), 0)
quad((inner_l[0], inner_r[0], apex_r, apex_l), 1)
quad((outer_r[-1], outer_l[-1], inner_l[-1], inner_r[-1]), 0)
quad((inner_r[-1], inner_l[-1], apex_l, apex_r), 1)

# Two curved arcs of dark watermelon seeds on BOTH red flesh faces (16 seeds per side = 32 total)
for sy in (-1.0, 1.0):
    for arc_r, count in ((0.092, 10), (0.068, 6)):
        for i in range(count):
            a = math.radians(-58.0 + 116.0 * (i + 0.5) / count + rng.uniform(-3.0, 3.0))
            sx = arc_r * math.sin(a)
            sz = R_OUT - arc_r * math.cos(a) + rng.uniform(-0.004, 0.004)
            t = max(0.0, min(1.0, (sz - 0.018) / (R_OUT * 0.85 - 0.018)))
            wy = W * (0.92 * (1.0 - t) + 0.35 * t)
            add_box(bm, uv_layer, (0.006, 0.004, 0.010), (sx, sy * wy, sz), mat_idx=2, bevel=0.0015)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="melon_slice",
        materials=[
            {"name": "tp_mslice_rind",  "rgba": [0.20, 0.46, 0.18, 1.0], "roughness": 0.50},
            {"name": "tp_mslice_flesh", "rgba": [0.86, 0.22, 0.24, 1.0], "roughness": 0.42},
            {"name": "tp_mslice_seed",  "rgba": [0.10, 0.08, 0.07, 1.0], "roughness": 0.35},
        ],
        donor_map={
            "tp_mslice_rind":  ["/res/Stage/D_MN05A/R50_00.arc", "model.bmd", "Q_Moss_LT"],
            "tp_mslice_flesh": ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_mslice_seed":  ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=26,
        geometry_code=GEOMETRY,
        sharp_angle_deg=40.0,
    )


if __name__ == "__main__":
    build()
