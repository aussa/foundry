from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Realistic compact slatted wooden wine cabinet: snug 4x4 bottle cubbies (~12cm each), overhanging top,
# and 13 translucent green wine bottles resting directly on each shelf via gravity with randomized depth & offset!
import random
rng = random.Random(55)

# Cabinet dimensions: 4 columns of 0.122m + 5 dividers of 0.016m = 0.568m wide; 4 rows of 0.125m + plinth/top = 0.70m tall
W = 0.580
D = 0.340
H = 0.640

# Backboard, left & right sides, overhanging beveled top, and base plinth
add_box(bm, uv_layer, (W, 0.020, H), (0.0, D * 0.5 - 0.010, H * 0.5 + 0.040), mat_idx=0, uv_scale=2.0)
for sx in (-W * 0.5 + 0.014, W * 0.5 - 0.014):
    add_box(bm, uv_layer, (0.028, D, H), (sx, 0.0, H * 0.5 + 0.040), mat_idx=0, bevel=0.004, uv_scale=2.0)
add_box(bm, uv_layer, (W + 0.050, D + 0.040, 0.036), (0.0, -0.005, H + 0.058), mat_idx=1, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (W + 0.012, D + 0.010, 0.050), (0.0,  0.000, 0.025), mat_idx=0, bevel=0.004, uv_scale=2.0)

# 4 horizontal shelves (top surface of shelf i is at sz + 0.008) & 3 inner vertical dividers
shelf_zs = (0.060, 0.195, 0.330, 0.465)
for sz in shelf_zs:
    add_box(bm, uv_layer, (W - 0.040, D - 0.024, 0.016), (0.0, -0.006, sz), mat_idx=1, uv_scale=2.2)
col_w = (W - 0.056) / 4.0
for ci in range(1, 4):
    vx = -W * 0.5 + 0.028 + ci * col_w
    add_box(bm, uv_layer, (0.014, D - 0.024, H - 0.040), (vx, -0.006, H * 0.5 + 0.040), mat_idx=1, uv_scale=2.2)

def add_horiz_bottle(bx, by_off, bz, roll):
    # Bottle radius = 0.040m; resting directly on shelf top at bz - 0.040 (gravity!)
    prof = [
        (0.034,  0.145, 2), (0.040,  0.137, 2), (0.040, -0.025, 2),
        (0.024, -0.060, 2), (0.014, -0.088, 2), (0.014, -0.132, 2),
        (0.017, -0.142, 2), (0.013, -0.144, 4), (0.011, -0.160, 4),
    ]
    rings = [[bm.verts.new((bx + r * math.cos(2 * math.pi * k / 12 + roll), by_off + y, bz + r * math.sin(2 * math.pi * k / 12 + roll))) for k in range(12)] for r, y, _ in prof]
    connect_rings(bm, uv_layer, rings, mat_fn=lambda i: prof[i][2], flip=True)
    cap_ring(bm, uv_layer, rings[0], 2)
    cap_ring(bm, uv_layer, rings[-1], 4, flip=True)
    # Parchment label band
    l_rings = [[bm.verts.new((bx + 0.0406 * math.cos(2 * math.pi * k / 12), by_off + y, bz + 0.0406 * math.sin(2 * math.pi * k / 12))) for k in range(12)] for y in (0.078, 0.004)]
    connect_rings(bm, uv_layer, l_rings, 3, flip=True)
    # Horizontal dark purple wine filling ~85% of the lying bottle (body + tapered shoulder + neck up to cork!)
    w_prof = [(0.032, 0.140), (0.036, 0.132), (0.036, -0.025), (0.021, -0.060), (0.011, -0.088), (0.011, -0.138)]
    w_rings = [[bm.verts.new((bx + r * math.cos(2 * math.pi * k / 10), by_off + y, bz - 0.002 + r * 0.88 * math.sin(2 * math.pi * k / 10))) for k in range(10)] for r, y in w_prof]
    connect_rings(bm, uv_layer, w_rings, 5, flip=True)
    cap_ring(bm, uv_layer, w_rings[0], 5)
    cap_ring(bm, uv_layer, w_rings[-1], 5, flip=True)

# Populate 13 of the 16 snug cubbies with randomized X offset, push-in depth, and roll (leaving 3 empty for realism!)
empty_slots = {(0, 3), (2, 2), (3, 1)}
for ri, sz in enumerate(shelf_zs):
    shelf_top = sz + 0.008
    bz = shelf_top + 0.040  # Exact gravity contact with shelf top!
    for ci in range(4):
        if (ri, ci) in empty_slots:
            continue
        cx = -W * 0.5 + 0.028 + (ci + 0.5) * col_w
        bx = cx + rng.uniform(-0.010, 0.010)
        by_off = rng.uniform(-0.024, 0.012)
        roll = rng.uniform(0.0, 6.28)
        add_horiz_bottle(bx, by_off, bz, roll)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wine_cabinet",
        materials=[
            {"name": "tp_wcab_frame", "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_wcab_slat",  "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.76},
            {"name": "tp_wcab_glass", "rgba": [0.14, 0.30, 0.16, 1.0], "roughness": 0.08, "alpha": 0.52, "ior": 1.50},
            {"name": "tp_wcab_label", "rgba": [0.90, 0.84, 0.70, 1.0], "roughness": 0.82},
            {"name": "tp_wcab_cork",  "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.88},
            {"name": "tp_wcab_wine",  "rgba": [0.22, 0.04, 0.18, 1.0], "roughness": 0.18, "tint": [0.30, 0.04, 0.26]},
        ],
        donor_map={
            "tp_wcab_frame": "wood_dark",
            "tp_wcab_slat":  "wood_plank",
            "tp_wcab_glass": "moss_green",
            "tp_wcab_label": "ceramic_cream",
            "tp_wcab_cork":  "wood_dark",
            "tp_wcab_wine":  "ceramic_cream",
        },
        size_units=70,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
