from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wrought-iron wall-mounted hanging shop sign: iron wall plate, scrolled bracket arm with diagonal brace,
# 2 iron hanging rings, and a framed wooden shop sign board with gold emblem
# 1. Wall mounting plate (x = 0.0) & horizontal wrought-iron bracket arm extending along +X (0..0.82)
add_box(bm, uv_layer, (0.036, 0.12, 0.56), (0.018, 0.0, 0.56), mat_idx=0, bevel=0.004, uv_scale=3.0)
add_tube(bm, uv_layer, [(0.02, 0.0, 0.78), (0.84, 0.0, 0.78)], 0.016, segs=8, samples=2, mat_idx=0)
add_sphere(bm, uv_layer, (0.85, 0.0, 0.78), 0.026, segs=8, rings=5, mat_idx=0)
# Scrolled diagonal iron brace supporting the arm
add_tube(bm, uv_layer, [(0.02, 0.0, 0.36), (0.24, 0.0, 0.62), (0.48, 0.0, 0.78)], 0.012, segs=6, samples=6, mat_idx=0)

# 2. 2 iron hanging rings suspending the wooden sign board (x = 0.28 and 0.66)
for rx in (0.28, 0.66):
    add_tube(bm, uv_layer, [(rx, 0.0, 0.78), (rx, 0.0, 0.66)], 0.010, segs=6, samples=2, mat_idx=0)

# 3. Framed wooden shop sign board hanging at z = 0.22..0.66, x = 0.18..0.76
add_box(bm, uv_layer, (0.58, 0.044, 0.44), (0.47, 0.0, 0.44), mat_idx=1, bevel=0.006, uv_scale=2.5)
# Iron top/bottom trim straps & central gold crest emblem on both faces
for sz in (0.24, 0.64):
    add_box(bm, uv_layer, (0.60, 0.052, 0.036), (0.47, 0.0, sz), mat_idx=0, uv_scale=3.0)
add_sphere(bm, uv_layer, (0.47, 0.0, 0.44), 0.11, segs=12, rings=6, scale=(1.0, 0.26, 1.0), mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="sign_hanging",
        materials=[
            {"name": "tp_shng_iron", "rgba": [0.20, 0.21, 0.24, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_shng_wood", "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.78},
            {"name": "tp_shng_gold", "rgba": [0.82, 0.66, 0.24, 1.0], "roughness": 0.30, "metallic": 0.88},
        ],
        donor_map={
            "tp_shng_iron": "iron_forged",
            "tp_shng_wood": "wood_dark",
            "tp_shng_gold": "gold_ornate",
        },
        size_units=86,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
