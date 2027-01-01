from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Hanging wrought-iron chain lantern: base pan, 4 corner iron posts, translucent warm glass panes, pyramidal cap & hanging ring
add_lathe(bm, uv_layer, [(0.075, 0.000), (0.088, 0.022), (0.082, 0.032)], segs=8, mat_fn=0)
# Translucent glass lantern core (4-sided) + glowing inner candle stub
add_box(bm, uv_layer, (0.118, 0.118, 0.195), (0.0, 0.0, 0.128), mat_idx=1, uv_scale=2.0)
add_lathe(bm, uv_layer, [(0.016, 0.032), (0.015, 0.115)], segs=10, mat_fn=2)

# 4 iron corner posts
for sx in (-0.062, 0.062):
    for sy in (-0.062, 0.062):
        add_box(bm, uv_layer, (0.012, 0.012, 0.205), (sx, sy, 0.130), mat_idx=0, uv_scale=4.0)

# Pyramidal iron roof cap + chimney + hanging ring
add_lathe(bm, uv_layer, [(0.105, 0.225), (0.095, 0.242), (0.042, 0.305), (0.024, 0.335), (0.010, 0.345)], segs=8, mat_fn=0)
r_pts = [(0.024 * math.cos(2 * math.pi * k / 10), 0.0, 0.365 + 0.024 * math.sin(2 * math.pi * k / 10)) for k in range(11)]
add_tube(bm, uv_layer, r_pts, 0.0045, segs=5, samples=11, mat_idx=0, cap_start=False, cap_end=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="lantern_hang",
        materials=[
            {"name": "tp_lhang_iron",   "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.86},
            {"name": "tp_lhang_glass",  "rgba": [0.96, 0.88, 0.66, 1.0], "roughness": 0.08, "alpha": 0.34, "ior": 1.50, "tint": [1.0, 0.90, 0.68]},
            {"name": "tp_lhang_candle", "rgba": [0.94, 0.88, 0.72, 1.0], "roughness": 0.50},
        ],
        donor_map={
            "tp_lhang_iron":   "iron_forged",
            "tp_lhang_glass":  "glass_smooth",
            "tp_lhang_candle": "ceramic_cream",
        },
        size_units=40,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
