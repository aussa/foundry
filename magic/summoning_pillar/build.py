from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall Twilight-style runic summoning obelisk pillar (2.40m tall): stepped stone plinth, tapered 4-sided obelisk monolith
# with glowing cyan vertical rune channels on all 4 faces, and a pyramidal capstone
# 1. Stepped square stone plinth (z = 0..0.38)
add_box(bm, uv_layer, (0.76, 0.76, 0.18), (0.0, 0.0, 0.09), mat_idx=0, bevel=0.016, uv_scale=1.5)
add_box(bm, uv_layer, (0.60, 0.60, 0.20), (0.0, 0.0, 0.28), mat_idx=0, bevel=0.014, uv_scale=1.5)

# 2. Tapered 4-sided stone obelisk shaft + pyramidal capstone (z = 0.38..2.40)
ob_prof = [(0.002, 0.38), (0.36, 0.38), (0.28, 1.98), (0.31, 2.02), (0.26, 2.06), (0.002, 2.40)]
add_lathe(bm, uv_layer, ob_prof, segs=4, mat_idx=0)

# 3. Glowing Twilight cyan runic inlay strips & diamond chevrons on all 4 faces
for a_deg in (45, 135, 225, 315):
    a = math.radians(a_deg)
    ca, sa = math.cos(a), math.sin(a)
    # Tapered face distance from center: ~0.25 at z=0.50 to ~0.20 at z=1.90
    add_tube(bm, uv_layer, [(ca * 0.250, sa * 0.250, 0.48), (ca * 0.202, sa * 0.202, 1.90)], 0.016, segs=5, samples=2, mat_idx=1)
    # 3 horizontal rune cross-bars along the obelisk face
    for rz, r_d in ((0.76, 0.240), (1.22, 0.224), (1.66, 0.210)):
        px, py = -sa, ca
        add_tube(bm, uv_layer, [(ca * r_d - px * 0.10, sa * r_d - py * 0.10, rz), (ca * r_d + px * 0.10, sa * r_d + py * 0.10, rz)], 0.014, segs=5, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="summoning_pillar",
        materials=[
            {"name": "tp_spil_stone", "rgba": [0.34, 0.35, 0.38, 1.0], "roughness": 0.88},
            {"name": "tp_spil_glow",  "rgba": [0.18, 0.90, 0.88, 1.0], "roughness": 0.16, "tint": [0.22, 0.98, 0.95]},
        ],
        donor_map={
            "tp_spil_stone": "stone_dark",
            "tp_spil_glow":  "ceramic_cream",
        },
        size_units=242,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
