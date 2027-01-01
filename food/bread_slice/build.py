from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cut rustic bread slice lying flat: golden-brown crust all around the outer edge, pale soft crumb on top & bottom
OUTLINE = [
    (-0.070, -0.046), ( 0.070, -0.046), ( 0.076, -0.010), ( 0.068,  0.032),
    ( 0.042,  0.056), ( 0.000,  0.064), (-0.042,  0.056), (-0.068,  0.032), (-0.076, -0.010),
]
H = 0.022
bot_o = [bm.verts.new((x, y, 0.0)) for x, y in OUTLINE]
top_o = [bm.verts.new((x, y, H)) for x, y in OUTLINE]
bot_i = [bm.verts.new((x * 0.88, y * 0.88, 0.0)) for x, y in OUTLINE]
top_i = [bm.verts.new((x * 0.88, y * 0.88, H)) for x, y in OUTLINE]

n = len(OUTLINE)
for k in range(n):
    kn = (k + 1) % n
    # Outer crust edge (material 0)
    f = bm.faces.new((bot_o[k], bot_o[kn], top_o[kn], top_o[k]))
    f.material_index = 0
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 5.0 + 0.5, lp.vert.co.z * 8.0)
    # Crust border rim on top & bottom (material 0)
    ft = bm.faces.new((top_o[k], top_o[kn], top_i[kn], top_i[k]))
    ft.material_index = 0
    for lp in ft.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 5.0 + 0.5, lp.vert.co.y * 5.0 + 0.5)
    fb = bm.faces.new((bot_o[kn], bot_o[k], bot_i[k], bot_i[kn]))
    fb.material_index = 0
    for lp in fb.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 5.0 + 0.5, lp.vert.co.y * 5.0 + 0.5)

# Inner pale crumb faces (material 1)
cap_ring(bm, uv_layer, bot_i, 1, flip=True, uv_scale=4.0)
cap_ring(bm, uv_layer, top_i, 1, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bread_slice",
        materials=[
            {"name": "tp_bslice_crust", "rgba": [0.74, 0.48, 0.22, 1.0], "roughness": 0.82},
            {"name": "tp_bslice_crumb", "rgba": [0.92, 0.86, 0.72, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_bslice_crust": ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
            "tp_bslice_crumb": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=16,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
