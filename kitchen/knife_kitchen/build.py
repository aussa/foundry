from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy kitchen cleaver / chef knife lying flat along X: riveted wooden handle + broad steel blade
# Wooden grip handle
add_box(bm, uv_layer, (0.115, 0.026, 0.018), (-0.115, 0.0, 0.010), mat_idx=0, bevel=0.004, uv_scale=4.0)
# 3 flush brass rivets positioned along the wooden handle
for rx in (-0.145, -0.115, -0.085):
    r_bot = [bm.verts.new((rx + 0.004 * math.cos(2 * math.pi * k / 8), 0.004 * math.sin(2 * math.pi * k / 8), 0.0005)) for k in range(8)]
    r_top = [bm.verts.new((rx + 0.004 * math.cos(2 * math.pi * k / 8), 0.004 * math.sin(2 * math.pi * k / 8), 0.0195)) for k in range(8)]
    connect_rings(bm, uv_layer, [r_bot, r_top], 2)
    cap_ring(bm, uv_layer, r_bot, 2, flip=True)
    cap_ring(bm, uv_layer, r_top, 2)

# Steel bolster collar seamlessly joining handle and blade
add_box(bm, uv_layer, (0.018, 0.030, 0.016), (-0.058, 0.0, 0.010), mat_idx=1, bevel=0.002, uv_scale=4.0)

# Broad forged steel cleaver blade extending cleanly into the bolster/handle
b_bot = [
    bm.verts.new((-0.066, -0.036, 0.008)),
    bm.verts.new(( 0.135, -0.036, 0.008)),
    bm.verts.new(( 0.148,  0.028, 0.006)),
    bm.verts.new((-0.066,  0.028, 0.006)),
]
b_top = [
    bm.verts.new((-0.066, -0.036, 0.009)),
    bm.verts.new(( 0.135, -0.036, 0.009)),
    bm.verts.new(( 0.148,  0.028, 0.013)),
    bm.verts.new((-0.066,  0.028, 0.013)),
]
for k in range(4):
    kn = (k + 1) % 4
    f = bm.faces.new((b_bot[k], b_bot[kn], b_top[kn], b_top[k]))
    f.material_index = 1
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 4.0 + 0.5, lp.vert.co.y * 4.0 + 0.5)
cap_ring(bm, uv_layer, b_bot, 1, flip=True, uv_scale=3.0)
cap_ring(bm, uv_layer, b_top, 1, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="knife_kitchen",
        materials=[
            {"name": "tp_knife_wood",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_knife_steel", "rgba": [0.62, 0.64, 0.68, 1.0], "roughness": 0.24, "metallic": 0.90},
            {"name": "tp_knife_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.30, "metallic": 0.85},
        ],
        donor_map={
            "tp_knife_wood":  "wood_dark",
            "tp_knife_steel": "iron_forged",
            "tp_knife_brass": "gold_ornate",
        },
        size_units=32,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
