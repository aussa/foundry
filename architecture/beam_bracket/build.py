from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved wooden architectural corbel / corner knee brace: vertical wall post, horizontal ceiling support arm,
# curved/arched diagonal timber knee brace, and forged iron mounting bolts
# 1. Vertical wall-mounted post (y = 0..0.16, z = 0..0.80)
add_box(bm, uv_layer, (0.16, 0.16, 0.80), (0.0, 0.08, 0.40), mat_idx=0, bevel=0.010, uv_scale=2.0)
# 2. Horizontal top support arm projecting forward (-Y: y = -0.64..0.16, z = 0.64..0.80)
add_box(bm, uv_layer, (0.16, 0.80, 0.16), (0.0, -0.24, 0.72), mat_idx=0, bevel=0.010, uv_scale=2.0)
# 3. Curved diagonal knee brace connecting post (z=0.14) to forward arm (y=-0.52)
brace_pts = [
    (0.0,  0.04, 0.14),
    (0.0, -0.14, 0.36),
    (0.0, -0.34, 0.54),
    (0.0, -0.52, 0.68),
]
add_tube(bm, uv_layer, brace_pts, (0.068, 0.056), segs=8, samples=8, mat_idx=0)
# 4. Forged iron reinforcement strap & bolts at the corner joint
add_box(bm, uv_layer, (0.172, 0.172, 0.05), (0.0, 0.08, 0.14), mat_idx=1, uv_scale=4.0)
add_box(bm, uv_layer, (0.172, 0.05, 0.172), (0.0, -0.52, 0.72), mat_idx=1, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="beam_bracket",
        materials=[
            {"name": "tp_bbrk_wood", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.78},
            {"name": "tp_bbrk_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.86},
        ],
        donor_map={
            "tp_bbrk_wood": "wood_dark",
            "tp_bbrk_iron": "iron_forged",
        },
        size_units=82,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
