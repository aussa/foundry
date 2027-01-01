from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall standing Hyrule Castle Town flagpole (3.40m tall): stepped octagonal stone base, tapered wooden mast,
# gilded brass orb finial, and a waving crimson & gold castle banner flying from the top
# 1. Stepped octagonal stone base (z = 0..0.38)
add_lathe(bm, uv_layer, [(0.002, 0.0), (0.34, 0.0), (0.32, 0.16), (0.22, 0.22), (0.18, 0.38), (0.002, 0.38)], segs=8, mat_idx=0)
# 2. Tall tapered wooden flagpole mast (z = 0.38..3.32) + gilded brass orb finial
add_tube(bm, uv_layer, [(0.0, 0.0, 0.36), (0.0, 0.0, 3.32)], [0.055, 0.028], segs=10, samples=2, mat_idx=1)
add_sphere(bm, uv_layer, (0.0, 0.0, 3.38), 0.068, segs=10, rings=6, mat_idx=2)

# 3. Waving crimson & gold rectangular town banner flying out along +X (x = 0.03..1.05, z = 2.66..3.24)
nx = 8
thick = 0.012
pts_top_f, pts_bot_f, pts_top_b, pts_bot_b = [], [], [], []
for i in range(nx + 1):
    u = i / float(nx)
    x = 0.03 + u * 1.02
    y_wave = math.sin(u * math.pi * 2.2) * 0.075 * u
    z_droop = -0.06 * (u ** 1.6)
    pts_top_f.append(bm.verts.new((x, y_wave - thick * 0.5, 3.24 + z_droop)))
    pts_bot_f.append(bm.verts.new((x, y_wave - thick * 0.5, 2.66 + z_droop)))
    pts_top_b.append(bm.verts.new((x, y_wave + thick * 0.5, 3.24 + z_droop)))
    pts_bot_b.append(bm.verts.new((x, y_wave + thick * 0.5, 2.66 + z_droop)))

for i in range(nx):
    m = 3 if i < nx - 1 else 2  # gold trim edge at fly end
    for q in (
        (pts_bot_f[i], pts_bot_f[i+1], pts_top_f[i+1], pts_top_f[i]),
        (pts_bot_b[i+1], pts_bot_b[i], pts_top_b[i], pts_top_b[i+1]),
        (pts_top_f[i], pts_top_f[i+1], pts_top_b[i+1], pts_top_b[i]),
        (pts_bot_b[i], pts_bot_b[i+1], pts_bot_f[i+1], pts_bot_f[i]),
    ):
        f = bm.faces.new(q)
        f.material_index = m
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.z * 2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="flagpole",
        materials=[
            {"name": "tp_fpol_stone", "rgba": [0.42, 0.41, 0.39, 1.0], "roughness": 0.88},
            {"name": "tp_fpol_wood",  "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.78},
            {"name": "tp_fpol_gold",  "rgba": [0.84, 0.68, 0.22, 1.0], "roughness": 0.28, "metallic": 0.90},
            {"name": "tp_fpol_red",   "rgba": [0.64, 0.14, 0.14, 1.0], "roughness": 0.86, "tint": [0.78, 0.18, 0.18]},
        ],
        donor_map={
            "tp_fpol_stone": "stone_dark",
            "tp_fpol_wood":  "wood_dark",
            "tp_fpol_gold":  "gold_ornate",
            "tp_fpol_red":   "ceramic_cream",
        },
        size_units=345,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
