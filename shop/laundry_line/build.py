from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Strung wooden-post laundry line with sagging rope and 3 gravity-draped garments whose top edges follow the rope
# between their 2 clothespins while hanging straight down vertically under gravity
for sx in (-0.95, 0.95):
    add_box(bm, uv_layer, (0.075, 0.075, 1.68), (sx, 0.0, 0.84), mat_idx=0, uv_scale=2.0)
    add_box(bm, uv_layer, (0.095, 0.095, 0.04), (sx, 0.0, 1.69), mat_idx=0, uv_scale=2.0)

def rope_z(x):
    t = x / 0.95
    return 1.44 + 0.14 * (t * t)

rope_pts = [(-0.95 + 1.90 * (i / 14.0), 0.0, rope_z(-0.95 + 1.90 * (i / 14.0))) for i in range(15)]
add_tube(bm, uv_layer, rope_pts, 0.008, segs=6, samples=15, mat_idx=1)

# 3 hanging garments: top edge pinned directly to rope_z(x) at left/right pins, fabric hanging straight down (-Z) with gravity folds
garments = [
    (-0.52, 0.36, 0.54, 2),  # forest green tunic
    ( 0.00, 0.32, 0.48, 3),  # cream linen towel
    ( 0.52, 0.34, 0.52, 4),  # crimson apron/cloth
]
for cx, gw, gh, gmat in garments:
    nx, nz = 6, 5
    thick = 0.010
    grid_f, grid_b = [], []
    for ix in range(nx + 1):
        u = ix / float(nx)
        x = cx - gw * 0.5 + u * gw
        z_top = rope_z(x)
        # Slight natural sag between the two outer pins
        pin_sag = -0.012 * math.sin(u * math.pi)
        col_f, col_b = [], []
        for iz in range(nz + 1):
            v = iz / float(nz)  # 0 at rope, 1 at bottom hem
            z = z_top + pin_sag * (1.0 - 0.5 * v) - v * gh
            # Gentle vertical gravity drape ripples (stronger toward bottom hem)
            y_ripple = math.sin(u * math.pi * 3.0 + cx) * 0.014 * (v ** 1.3)
            col_f.append(bm.verts.new((x, y_ripple - thick * 0.5, z)))
            col_b.append(bm.verts.new((x, y_ripple + thick * 0.5, z)))
        grid_f.append(col_f)
        grid_b.append(col_b)

    def make_q(v0, v1, v2, v3):
        f = bm.faces.new((v0, v1, v2, v3))
        f.material_index = gmat
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.5, loop.vert.co.z * 2.5)

    for ix in range(nx):
        for iz in range(nz):
            make_q(grid_f[ix][iz], grid_f[ix+1][iz], grid_f[ix+1][iz+1], grid_f[ix][iz+1])
            make_q(grid_b[ix+1][iz], grid_b[ix][iz], grid_b[ix][iz+1], grid_b[ix+1][iz+1])
    for ix in range(nx):
        make_q(grid_b[ix][0], grid_b[ix+1][0], grid_f[ix+1][0], grid_f[ix][0])
        make_q(grid_f[ix][nz], grid_f[ix+1][nz], grid_b[ix+1][nz], grid_b[ix][nz])
    for iz in range(nz):
        make_q(grid_b[0][iz], grid_f[0][iz], grid_f[0][iz+1], grid_b[0][iz+1])
        make_q(grid_f[nx][iz], grid_b[nx][iz], grid_b[nx][iz+1], grid_f[nx][iz+1])

    # 2 wooden clothespins clamping the top corners directly onto the rope
    for px in (cx - gw * 0.44, cx + gw * 0.44):
        add_box(bm, uv_layer, (0.014, 0.024, 0.052), (px, 0.0, rope_z(px) + 0.012), mat_idx=0, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="laundry_line",
        materials=[
            {"name": "tp_laund_wood",  "rgba": [0.38, 0.25, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_laund_rope",  "rgba": [0.68, 0.58, 0.40, 1.0], "roughness": 0.88, "tint": [0.78, 0.68, 0.48]},
            {"name": "tp_laund_green", "rgba": [0.20, 0.42, 0.24, 1.0], "roughness": 0.88, "tint": [0.26, 0.52, 0.30]},
            {"name": "tp_laund_cream", "rgba": [0.88, 0.83, 0.72, 1.0], "roughness": 0.88, "tint": [0.94, 0.89, 0.78]},
            {"name": "tp_laund_red",   "rgba": [0.62, 0.18, 0.18, 1.0], "roughness": 0.88, "tint": [0.74, 0.22, 0.22]},
        ],
        donor_map={
            "tp_laund_wood":  "wood_plank",
            "tp_laund_rope":  "wicker_woven",
            "tp_laund_green": "ceramic_cream",
            "tp_laund_cream": "ceramic_cream",
            "tp_laund_red":   "ceramic_cream",
        },
        size_units=198,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
