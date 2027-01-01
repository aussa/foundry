from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Artist's wooden thumb-hole palette lying flat with 5 colorful paint dabs and 2 paintbrushes resting on it
# Curved wooden palette ring (extruded kidney-ish oval with thumb-hole cutout near (-0.065, -0.025))
# Built as a smooth ring of 16 radial segments around the thumb hole, extended asymmetrically
n_seg = 16
th_x, th_y = -0.065, -0.025
r_in = 0.018
z0, z1 = 0.0, 0.008
bot_in, bot_out, top_in, top_out = [], [], [], []
for i in range(n_seg):
    a = 2.0 * math.pi * i / n_seg
    ca, sa = math.cos(a), math.sin(a)
    ix = th_x + ca * r_in
    iy = th_y + sa * r_in
    # Asymmetric outer radius: wider toward +X and +Y for classic kidney palette shape
    ox = 0.010 + ca * 0.125
    oy = 0.005 + sa * 0.095
    # Slight indentation near bottom-left
    if ca < -0.2 and sa < -0.3:
        ox *= 0.85
        oy *= 0.85
    bot_in.append(bm.verts.new((ix, iy, z0)))
    bot_out.append(bm.verts.new((ox, oy, z0)))
    top_in.append(bm.verts.new((ix, iy, z1)))
    top_out.append(bm.verts.new((ox, oy, z1)))

for i in range(n_seg):
    j = (i + 1) % n_seg
    for quad in (
        (top_in[i], top_out[i], top_out[j], top_in[j]),
        (bot_out[i], bot_in[i], bot_in[j], bot_out[j]),
        (bot_out[i], bot_out[j], top_out[j], top_out[i]),
        (bot_in[j], bot_in[i], top_in[i], top_in[j]),
    ):
        f = bm.faces.new(quad)
        f.material_index = 0
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 4.0, loop.vert.co.y * 4.0)

# 5 paint dabs arranged along the upper-right arc of the palette
dabs = [
    (-0.045,  0.058, 1),  # red
    ( 0.010,  0.068, 2),  # yellow
    ( 0.065,  0.055, 3),  # blue
    ( 0.095,  0.012, 4),  # green
    ( 0.078, -0.040, 5),  # white
]
for dx, dy, mat in dabs:
    add_sphere(bm, uv_layer, (dx, dy, 0.011), 0.016, segs=10, rings=5, scale=(1.0, 1.0, 0.35), mat_idx=mat)

# 2 wooden paintbrushes resting across the palette (handle + brass ferrule + bristle tip)
for (p0, p1, p2, tip_mat) in (
    ((-0.11, -0.075, 0.013), (0.04, -0.020, 0.013), (0.075, -0.008, 0.013), 1),
    ((-0.09, -0.095, 0.013), (0.06, -0.055, 0.013), (0.092, -0.046, 0.013), 3),
):
    add_tube(bm, uv_layer, [p0, p1], [0.0032, 0.0042], segs=6, samples=2, mat_idx=6)
    add_tube(bm, uv_layer, [p1, p2], [0.0045, 0.0012], segs=6, samples=2, mat_idx=tip_mat)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="paint_palette",
        materials=[
            {"name": "tp_pal_wood",   "rgba": [0.58, 0.40, 0.22, 1.0], "roughness": 0.72},
            {"name": "tp_pal_red",    "rgba": [0.76, 0.14, 0.12, 1.0], "roughness": 0.45, "tint": [0.88, 0.18, 0.15]},
            {"name": "tp_pal_yellow", "rgba": [0.88, 0.72, 0.14, 1.0], "roughness": 0.45, "tint": [0.95, 0.80, 0.18]},
            {"name": "tp_pal_blue",   "rgba": [0.16, 0.34, 0.72, 1.0], "roughness": 0.45, "tint": [0.20, 0.42, 0.85]},
            {"name": "tp_pal_green",  "rgba": [0.18, 0.56, 0.22, 1.0], "roughness": 0.45, "tint": [0.24, 0.68, 0.28]},
            {"name": "tp_pal_white",  "rgba": [0.92, 0.90, 0.85, 1.0], "roughness": 0.48, "tint": [0.96, 0.95, 0.90]},
            {"name": "tp_pal_brush",  "rgba": [0.30, 0.18, 0.10, 1.0], "roughness": 0.70},
        ],
        donor_map={
            "tp_pal_wood":   "wood_plank",
            "tp_pal_red":    "ceramic_cream",
            "tp_pal_yellow": "ceramic_cream",
            "tp_pal_blue":   "ceramic_cream",
            "tp_pal_green":  "ceramic_cream",
            "tp_pal_white":  "ceramic_cream",
            "tp_pal_brush":  "wood_dark",
        },
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
