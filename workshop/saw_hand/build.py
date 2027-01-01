from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carpenter's hand saw lying flat: wooden D-grip handle with 3 brass rivets and a tapered steel saw blade with 22 real 3D triangular saw teeth!
z_mid = 0.012
# 1. Wooden D-grip handle on the left (x = -0.24 to -0.14)
add_box(bm, uv_layer, (0.036, 0.115, 0.022), (-0.155, 0.0, z_mid), mat_idx=0, bevel=0.003, uv_scale=3.0)
add_box(bm, uv_layer, (0.024, 0.105, 0.020), (-0.235, 0.0, z_mid), mat_idx=0, bevel=0.003, uv_scale=3.0)
add_box(bm, uv_layer, (0.095, 0.024, 0.020), (-0.195,  0.046, z_mid), mat_idx=0, bevel=0.003, uv_scale=3.0)
add_box(bm, uv_layer, (0.095, 0.024, 0.020), (-0.195, -0.046, z_mid), mat_idx=0, bevel=0.003, uv_scale=3.0)
for ry in (-0.032, 0.0, 0.032):
    add_tube(bm, uv_layer, [(-0.152, ry, z_mid - 0.012), (-0.152, ry, z_mid + 0.012)], 0.005, segs=8, samples=2, mat_idx=2)

# 2. Tapered flat steel saw blade extending along +X (-0.14 to +0.26)
# Back spine tapers from y=+0.050 at handle to y=+0.036 at tip; toothed cutting edge runs straight at y=-0.048
x0, x1 = -0.14, 0.26
y_cut = -0.048
th = 0.0022
# Main blade plate
v_b = [
    bm.verts.new((x0, y_cut, z_mid - th * 0.5)), bm.verts.new((x1, y_cut, z_mid - th * 0.5)),
    bm.verts.new((x1, 0.030, z_mid - th * 0.5)), bm.verts.new((x0, 0.052, z_mid - th * 0.5)),
]
v_t = [
    bm.verts.new((x0, y_cut, z_mid + th * 0.5)), bm.verts.new((x1, y_cut, z_mid + th * 0.5)),
    bm.verts.new((x1, 0.030, z_mid + th * 0.5)), bm.verts.new((x0, 0.052, z_mid + th * 0.5)),
]
for q in (
    (v_t[0], v_t[1], v_t[2], v_t[3]),
    (v_b[3], v_b[2], v_b[1], v_b[0]),
    (v_b[0], v_b[1], v_t[1], v_t[0]),
    (v_b[1], v_b[2], v_t[2], v_t[1]),
    (v_b[2], v_b[3], v_t[3], v_t[2]),
    (v_b[3], v_b[0], v_t[0], v_t[3]),
):
    f = bm.faces.new(q)
    f.material_index = 1
    for loop in f.loops:
        loop[uv_layer].uv = (loop.vert.co.x * 4.0, loop.vert.co.y * 4.0)

# 3. 22 crisp triangular 3D saw teeth along the cutting edge (y = -0.048 down to -0.060)
n_teeth = 22
dx = (x1 - x0 - 0.012) / n_teeth
for i in range(n_teeth):
    tx0 = x0 + 0.008 + i * dx
    tx1 = tx0 + dx * 0.92
    txm = tx0 + dx * 0.62  # raked forward slightly like a real crosscut saw tooth
    tb = [
        bm.verts.new((tx0, y_cut + 0.001, z_mid - th * 0.5)),
        bm.verts.new((tx1, y_cut + 0.001, z_mid - th * 0.5)),
        bm.verts.new((txm, y_cut - 0.011, z_mid - th * 0.5)),
    ]
    tt = [
        bm.verts.new((tx0, y_cut + 0.001, z_mid + th * 0.5)),
        bm.verts.new((tx1, y_cut + 0.001, z_mid + th * 0.5)),
        bm.verts.new((txm, y_cut - 0.011, z_mid + th * 0.5)),
    ]
    for face_v in (
        (tt[0], tt[2], tt[1]),
        (tb[1], tb[2], tb[0]),
        (tb[0], tb[2], tt[2], tt[0]),
        (tb[2], tb[1], tt[1], tt[2]),
    ):
        f = bm.faces.new(face_v)
        f.material_index = 1
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 4.0, loop.vert.co.y * 4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="saw_hand",
        materials=[
            {"name": "tp_saw_wood",  "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.72},
            {"name": "tp_saw_steel", "rgba": [0.58, 0.60, 0.64, 1.0], "roughness": 0.28, "metallic": 0.90},
            {"name": "tp_saw_brass", "rgba": [0.80, 0.62, 0.24, 1.0], "roughness": 0.30, "metallic": 0.88},
        ],
        donor_map={
            "tp_saw_wood":  "wood_dark",
            "tp_saw_steel": "iron_forged",
            "tp_saw_brass": "gold_band",
        },
        size_units=52,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
