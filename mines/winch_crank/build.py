from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Hand-cranked mine cable/rope winch drum on heavy timber A-frame stand with coiled rope, iron ratchet gear & hand crank
# 1. Heavy timber base skids & A-frame side uprights (x = ±0.34)
for sx in (-0.34, 0.34):
    add_box(bm, uv_layer, (0.09, 0.72, 0.08), (sx, 0.0, 0.04), mat_idx=0, bevel=0.006, uv_scale=2.0)
    add_tube(bm, uv_layer, [(sx, -0.28, 0.07), (sx, 0.0, 0.66)], 0.042, segs=6, samples=2, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.28, 0.07), (sx, 0.0, 0.66)], 0.042, segs=6, samples=2, mat_idx=0)
# Crossbars connecting left & right skids
for sy in (-0.28, 0.28):
    add_box(bm, uv_layer, (0.76, 0.08, 0.07), (0.0, sy, 0.04), mat_idx=0, uv_scale=2.0)

# 2. Central iron axle + wooden cable drum with flanged iron end plates (z = 0.64)
add_tube(bm, uv_layer, [(-0.46, 0.0, 0.64), (0.50, 0.0, 0.64)], 0.024, segs=8, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(-0.26, 0.0, 0.64), (0.26, 0.0, 0.64)], 0.125, segs=16, samples=2, mat_idx=0)
for sx in (-0.26, 0.26):
    add_tube(bm, uv_layer, [(sx - 0.014, 0.0, 0.64), (sx + 0.014, 0.0, 0.64)], 0.21, segs=16, samples=2, mat_idx=1)

# 3. 8 dense wraps of thick hemp rope coiled around the drum + trailing rope end
for i in range(8):
    rx = -0.21 + i * 0.060
    pts = [(rx, math.cos(2 * math.pi * k / 16) * 0.142, 0.64 + math.sin(2 * math.pi * k / 16) * 0.142) for k in range(17)]
    add_tube(bm, uv_layer, pts, 0.022, segs=6, samples=16, mat_idx=2, cap_start=False, cap_end=False)

# 4. Iron hand crank arm & wooden grip on the +X end
add_tube(bm, uv_layer, [(0.49, 0.0, 0.64), (0.49, -0.18, 0.50)], 0.016, segs=6, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(0.49, -0.18, 0.50), (0.64, -0.18, 0.50)], 0.020, segs=8, samples=2, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="winch_crank",
        materials=[
            {"name": "tp_wnch_wood", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_wnch_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_wnch_rope", "rgba": [0.70, 0.58, 0.38, 1.0], "roughness": 0.88, "tint": [0.80, 0.68, 0.46]},
        ],
        donor_map={
            "tp_wnch_wood": "wood_dark",
            "tp_wnch_iron": "iron_forged",
            "tp_wnch_rope": "wicker_woven",
        },
        size_units=100,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
