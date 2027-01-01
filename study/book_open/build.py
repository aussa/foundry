from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Realistic detailed open hardcover book: leather covers with gold corner clasps, curved spine,
# SMOOTH continuously curved left/right page blocks (zero stair-stepping), dense page-edge striations,
# TP-style angular script glyphs following the page slope, and a draped red silk ribbon bookmark.

# 1. Leather covers & curved spine (resting flat on z=0)
add_box(bm, uv_layer, (0.174, 0.248, 0.006), (-0.095, 0.0, 0.003), mat_idx=0, uv_scale=3.0)
add_box(bm, uv_layer, (0.174, 0.248, 0.006), ( 0.095, 0.0, 0.003), mat_idx=0, uv_scale=3.0)
add_box(bm, uv_layer, (0.026, 0.250, 0.008), ( 0.000, 0.0, 0.004), mat_idx=0, uv_scale=3.0)
for sx in (-1.0, 1.0):
    for sy in (-1.0, 1.0):
        add_box(bm, uv_layer, (0.022, 0.022, 0.008), (sx * 0.172, sy * 0.114, 0.004), mat_idx=4, uv_scale=4.0)

def page_arch_z(t):
    # Smooth realistic book page arch: dips into the spine crease, swells gracefully, tapers to outer edge
    return 0.011 + 0.022 * math.sin(math.pi * (t ** 0.72)) + 0.006 * (1.0 - t)

# 2. Smooth continuously curved left & right page blocks (extruded 2D profile along Y)
n_seg = 12
hy = 0.115
for side in (-1.0, 1.0):
    xs = [side * (0.003 + (i / float(n_seg)) * 0.162) for i in range(n_seg + 1)]
    zs_top = [page_arch_z(i / float(n_seg)) for i in range(n_seg + 1)]
    z_bot = 0.006

    # Create front (-hy) and back (+hy) top & bottom vertex rows
    ft = [bm.verts.new((xs[i], -hy, zs_top[i])) for i in range(n_seg + 1)]
    bt = [bm.verts.new((xs[i],  hy, zs_top[i])) for i in range(n_seg + 1)]
    fb = [bm.verts.new((xs[i], -hy, z_bot))     for i in range(n_seg + 1)]
    bb = [bm.verts.new((xs[i],  hy, z_bot))     for i in range(n_seg + 1)]

    def make_quad(v0, v1, v2, v3, mat_idx):
        f = bm.faces.new((v0, v1, v2, v3) if side > 0 else (v3, v2, v1, v0))
        f.material_index = mat_idx
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.y * 3.0 + loop.vert.co.z * 3.0)

    for i in range(n_seg):
        make_quad(ft[i], ft[i+1], bt[i+1], bt[i], 1)  # top curved page surface
        make_quad(bb[i], bb[i+1], fb[i+1], fb[i], 1)  # bottom resting on cover
        make_quad(fb[i], fb[i+1], ft[i+1], ft[i], 1)  # front page edge
        make_quad(bt[i], bt[i+1], bb[i+1], bb[i], 1)  # back page edge
    # Inner spine wall & outer page edge
    make_quad(fb[0], ft[0], bt[0], bb[0], 1)
    make_quad(bb[n_seg], bt[n_seg], ft[n_seg], fb[n_seg], 1)

    # 3. Dense darker-parchment page-edge striations smoothly following the curve on front, back & outer edges
    for k in range(1, 10):
        frac = k / 10.0
        for sy_edge in (-hy - 0.0005, hy + 0.0005):
            pts = [(xs[i], sy_edge, z_bot + (zs_top[i] - z_bot) * frac) for i in range(0, n_seg + 1, 2)]
            add_tube(bm, uv_layer, pts, 0.00045, segs=4, samples=len(pts), mat_idx=2)
        z_out = z_bot + (zs_top[n_seg] - z_bot) * frac
        add_tube(bm, uv_layer, [(xs[n_seg] + side * 0.0005, -hy, z_out), (xs[n_seg] + side * 0.0005, hy, z_out)], 0.00045, segs=4, samples=2, mat_idx=2)

# 4. Fake Twilight Princess Hylian-style angular script glyphs on both open pages
for side in (-1.0, 1.0):
    for row in range(7):
        y_row = 0.082 - row * 0.026
        n_glyphs = 6 if row < 6 else 4
        for g in range(n_glyphs):
            t_g = 0.16 + g * 0.12
            gx = side * (0.003 + t_g * 0.162)
            gz = page_arch_z(t_g) + 0.0008
            gw = 0.009 + ((row * 3 + g * 5) % 3) * 0.003
            add_box(bm, uv_layer, (gw, 0.0028, 0.0008), (gx, y_row, gz), mat_idx=2, uv_scale=4.0)
            if (row + g) % 2 == 0:
                add_box(bm, uv_layer, (0.0025, 0.0085, 0.0008), (gx + side * 0.003, y_row + 0.003, gz), mat_idx=2, uv_scale=4.0)

# 5. Draped red silk ribbon bookmark down the center crease and curling out the bottom
add_tube(bm, uv_layer, [(0.0, 0.108, 0.017), (0.0, 0.0, 0.017), (0.0, -0.115, 0.016), (0.008, -0.145, 0.005), (0.018, -0.182, 0.0025)], 0.0032, segs=6, samples=10, mat_idx=3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="book_open",
        materials=[
            {"name": "tp_bopen_cover",  "rgba": [0.32, 0.14, 0.10, 1.0], "roughness": 0.72, "tint": [0.45, 0.22, 0.16]},
            {"name": "tp_bopen_page",   "rgba": [0.85, 0.79, 0.67, 1.0], "roughness": 0.85, "tint": [0.92, 0.87, 0.75]},
            {"name": "tp_bopen_lines",  "rgba": [0.42, 0.35, 0.26, 1.0], "roughness": 0.90, "tint": [0.48, 0.40, 0.30]},
            {"name": "tp_bopen_ribbon", "rgba": [0.68, 0.12, 0.12, 1.0], "roughness": 0.65, "tint": [0.82, 0.18, 0.16]},
            {"name": "tp_bopen_gold",   "rgba": [0.78, 0.62, 0.24, 1.0], "roughness": 0.32, "metallic": 0.85},
        ],
        donor_map={
            "tp_bopen_cover":  "wood_dark",
            "tp_bopen_page":   "ceramic_cream",
            "tp_bopen_lines":  "ceramic_cream",
            "tp_bopen_ribbon": "ceramic_cream",
            "tp_bopen_gold":   "gold_band",
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
