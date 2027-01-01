from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Standing wooden weaving loom: heavy 4-post timber frame, top & bottom cloth beams,
# stretched cream warp threads, partially woven crimson cloth section with gold stripe, and beater bar
# 1. Heavy timber 4-post frame (1.16w x 0.72d x 1.56h)
for sx in (-0.54, 0.54):
    for sy in (-0.32, 0.32):
        add_box(bm, uv_layer, (0.072, 0.072, 1.56), (sx, sy, 0.78), mat_idx=0, uv_scale=2.0)
    # Side horizontal rails (bottom, mid, top)
    for sz in (0.16, 0.82, 1.50):
        add_box(bm, uv_layer, (0.060, 0.68, 0.064), (sx, 0.0, sz), mat_idx=0, uv_scale=2.0)
# Front & back top/bottom crossbeams
for sy in (-0.32, 0.32):
    add_box(bm, uv_layer, (1.16, 0.064, 0.068), (0.0, sy, 1.50), mat_idx=0, uv_scale=2.0)
    add_box(bm, uv_layer, (1.16, 0.060, 0.060), (0.0, sy, 0.16), mat_idx=0, uv_scale=2.0)

# 2. Cylindrical cloth/warp rollers at top (z=1.34) and bottom (z=0.38)
add_tube(bm, uv_layer, [(-0.54, 0.0, 1.34), (0.54, 0.0, 1.34)], 0.044, segs=12, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-0.54, 0.0, 0.38), (0.54, 0.0, 0.38)], 0.048, segs=12, samples=2, mat_idx=0)

# 3. Partially woven crimson cloth panel on the lower half (z=0.38..0.88) + gold decorative stripe
add_box(bm, uv_layer, (0.86, 0.014, 0.50), (0.0, 0.0, 0.63), mat_idx=1, uv_scale=2.5)
add_box(bm, uv_layer, (0.862, 0.016, 0.042), (0.0, 0.0, 0.78), mat_idx=3, uv_scale=3.0)
# Wooden beater/heddle bar resting right at the weaving line (z=0.89)
add_box(bm, uv_layer, (1.02, 0.045, 0.045), (0.0, 0.0, 0.89), mat_idx=0, uv_scale=2.5)

# 4. 11 taut cream warp threads stretched vertically from the weaving line up to the top beam (z=0.89..1.34)
for i in range(11):
    wx = -0.40 + i * 0.080
    add_tube(bm, uv_layer, [(wx, 0.0, 0.89), (wx, 0.0, 1.34)], 0.004, segs=4, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="loom",
        materials=[
            {"name": "tp_loom_wood",  "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.78},
            {"name": "tp_loom_cloth", "rgba": [0.60, 0.15, 0.16, 1.0], "roughness": 0.88, "tint": [0.74, 0.20, 0.20]},
            {"name": "tp_loom_warp",  "rgba": [0.88, 0.83, 0.70, 1.0], "roughness": 0.88, "tint": [0.94, 0.89, 0.76]},
            {"name": "tp_loom_gold",  "rgba": [0.82, 0.66, 0.24, 1.0], "roughness": 0.45, "metallic": 0.60},
        ],
        donor_map={
            "tp_loom_wood":  "wood_plank",
            "tp_loom_cloth": "ceramic_cream",
            "tp_loom_warp":  "ceramic_cream",
            "tp_loom_gold":  "gold_band",
        },
        size_units=158,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
