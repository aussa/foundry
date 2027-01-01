from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cloth-head mop standing upright: wooden handle, iron clamp collar, and 22 individual drooping cloth strands splaying on floor
import random
rng = random.Random(23)

add_tube(bm, uv_layer, [(0.0, 0.0, 0.160), (0.0, 0.0, 1.240)], 0.015, segs=8, samples=4, mat_idx=0)
add_lathe(bm, uv_layer, [(0.024, 0.155), (0.030, 0.175), (0.022, 0.195)], segs=12, mat_fn=2)

# 22 individual curved cloth mop strands hanging from the clamp and splaying outward on the floor
for i in range(22):
    a = 2 * math.pi * i / 22.0 + rng.uniform(-0.1, 0.1)
    r_out = rng.uniform(0.085, 0.135)
    pts = [
        (0.018 * math.cos(a), 0.018 * math.sin(a), 0.168),
        (r_out * 0.52 * math.cos(a), r_out * 0.52 * math.sin(a), 0.075),
        (r_out * 0.88 * math.cos(a), r_out * 0.88 * math.sin(a), 0.014),
        (r_out * 1.15 * math.cos(a), r_out * 1.15 * math.sin(a), 0.008),
    ]
    add_tube(bm, uv_layer, pts, (0.007, 0.005), segs=5, samples=6, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mop",
        materials=[
            {"name": "tp_mop_wood",  "rgba": [0.48, 0.30, 0.16, 1.0], "roughness": 0.80},
            {"name": "tp_mop_cloth", "rgba": [0.84, 0.80, 0.72, 1.0], "roughness": 0.90},
            {"name": "tp_mop_iron",  "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
        ],
        donor_map={
            "tp_mop_wood":  "wood_dark",
            "tp_mop_cloth": "ceramic_cream",
            "tp_mop_iron":  "iron_forged",
        },
        size_units=124,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
