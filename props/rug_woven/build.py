from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed fringed woven floor rug: crimson body, gold border, central geometric diamond medallions, and 18 fringe hairs per end
add_box(bm, uv_layer, (1.800, 1.200, 0.012), (0.0, 0.0, 0.006), mat_idx=0, bevel=0.003, uv_scale=1.2)
# Gold border trim frame on top
add_box(bm, uv_layer, (1.680, 0.055, 0.004), ( 0.000,  0.540, 0.013), mat_idx=1, uv_scale=2.0)
add_box(bm, uv_layer, (1.680, 0.055, 0.004), ( 0.000, -0.540, 0.013), mat_idx=1, uv_scale=2.0)
add_box(bm, uv_layer, (0.055, 1.140, 0.004), (-0.810,  0.000, 0.013), mat_idx=1, uv_scale=2.0)
add_box(bm, uv_layer, (0.055, 1.140, 0.004), ( 0.810,  0.000, 0.013), mat_idx=1, uv_scale=2.0)

# Central woven diamond medallion pattern (3 diamonds along X)
for cx, r in ((-0.46, 0.22), (0.0, 0.30), (0.46, 0.22)):
    pts = [bm.verts.new((cx + r, 0.0, 0.0145)), bm.verts.new((cx, r * 0.72, 0.0145)), bm.verts.new((cx - r, 0.0, 0.0145)), bm.verts.new((cx, -r * 0.72, 0.0145))]
    f = bm.faces.new(pts)
    f.material_index = 1
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 2.0 + 0.5, lp.vert.co.y * 2.0 + 0.5)

# 18 individual fringe tassel hairs along both ends (+X and -X)
for sx in (-1.0, 1.0):
    for i in range(18):
        fy = -0.55 + 1.10 * i / 17.0
        add_box(bm, uv_layer, (0.085, 0.012, 0.005), (sx * 0.940, fy, 0.003), mat_idx=2, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rug_woven",
        materials=[
            {"name": "tp_rug_body",   "rgba": [0.62, 0.20, 0.16, 1.0], "roughness": 0.90, "tint": [0.70, 0.22, 0.18], "wrap": "mirror"},
            {"name": "tp_rug_border", "rgba": [0.76, 0.58, 0.22, 1.0], "roughness": 0.84, "wrap": "repeat"},
            {"name": "tp_rug_fringe", "rgba": [0.88, 0.82, 0.68, 1.0], "roughness": 0.92},
        ],
        donor_map={
            "tp_rug_body":   "ceramic_cream",
            "tp_rug_border": "gold_band",
            "tp_rug_fringe": "ceramic_cream",
        },
        size_units=196,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
