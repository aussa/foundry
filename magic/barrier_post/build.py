from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Glowing runic ward boundary pylon / barrier post (1.35m tall): stepped stone base, iron-collared stone post,
# 4 curved brass claw prongs cradling a glowing hexagonal cyan ward crystal prism at the top
# 1. Stepped stone base & tapered octagonal post (z = 0..0.92)
post_prof = [(0.002, 0.0), (0.24, 0.0), (0.22, 0.14), (0.14, 0.20), (0.11, 0.88), (0.15, 0.94), (0.002, 0.94)]
add_lathe(bm, uv_layer, post_prof, segs=8, mat_idx=0)
# Forged iron collar band around the upper post
add_lathe(bm, uv_layer, [(0.125, 0.72), (0.135, 0.78), (0.125, 0.84)], segs=8, mat_idx=1, cap_bot=False, cap_top=False)

# 2. 4 curved brass prongs rising from the top of the post (z = 0.92..1.20) to cradle the crystal
for i in range(4):
    a = math.radians(45 + i * 90)
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(ca * 0.11, sa * 0.11, 0.92), (ca * 0.15, sa * 0.15, 1.06), (ca * 0.10, sa * 0.10, 1.22)], [0.016, 0.012, 0.005], segs=6, samples=5, mat_idx=2)

# 3. Glowing double-pointed hexagonal cyan ward crystal prism (z = 0.96..1.36)
crys_prof = [(0.002, 0.96), (0.085, 1.08), (0.085, 1.22), (0.002, 1.36)]
add_lathe(bm, uv_layer, crys_prof, segs=6, mat_idx=3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="barrier_post",
        materials=[
            {"name": "tp_bpos_stone", "rgba": [0.36, 0.37, 0.40, 1.0], "roughness": 0.88},
            {"name": "tp_bpos_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_bpos_brass", "rgba": [0.80, 0.62, 0.22, 1.0], "roughness": 0.30, "metallic": 0.88},
            {"name": "tp_bpos_glow",  "rgba": [0.18, 0.90, 0.88, 1.0], "roughness": 0.14, "tint": [0.22, 0.98, 0.95]},
        ],
        donor_map={
            "tp_bpos_stone": "stone_dark",
            "tp_bpos_iron":  "iron_forged",
            "tp_bpos_brass": "gold_band",
            "tp_bpos_glow":  "ceramic_cream",
        },
        size_units=138,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
