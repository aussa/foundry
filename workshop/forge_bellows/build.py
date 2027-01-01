from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Blacksmith's leather & wood air bellows: two teardrop wooden paddles hinged at the front nozzle,
# pleated accordion leather chamber between them, brass rivets, and a tapered forged iron nozzle
# 1. Lower & upper teardrop wooden paddles (angled open slightly toward the handles at -Y)
for idx, (z_front, z_back) in enumerate(((0.032, 0.018), (0.048, 0.145))):
    pts = [
        (0.0,  0.14, z_front),
        (0.0,  0.04, z_front * 0.7 + z_back * 0.3),
        (0.0, -0.10, z_front * 0.3 + z_back * 0.7),
        (0.0, -0.22, z_back),
    ]
    add_tube(bm, uv_layer, pts, [(0.008, 0.032), (0.009, 0.105), (0.009, 0.098), (0.008, 0.024)], segs=10, samples=4, mat_idx=0)
    # Wooden handle extending further back (-Y)
    add_tube(bm, uv_layer, [(0.0, -0.21, z_back), (0.0, -0.34, z_back + (0.025 if idx == 1 else -0.005))], 0.014, segs=8, samples=2, mat_idx=0)

# 2. Pleated accordion leather chamber between the two paddles (3 stacked ribs)
for k in range(3):
    f = (k + 0.5) / 3.0
    z_f = 0.032 + (0.048 - 0.032) * f
    z_b = 0.018 + (0.145 - 0.018) * f
    pts = [(0.0, 0.12, z_f), (0.0, 0.03, z_f * 0.65 + z_b * 0.35), (0.0, -0.10, z_f * 0.3 + z_b * 0.7), (0.0, -0.19, z_b)]
    add_tube(bm, uv_layer, pts, [(0.014, 0.028), (0.020, 0.096), (0.022, 0.088), (0.018, 0.026)], segs=10, samples=4, mat_idx=1)

# 3. Tapered forged iron nozzle extending forward (+Y)
add_tube(bm, uv_layer, [(0.0, 0.13, 0.040), (0.0, 0.28, 0.040)], [0.026, 0.011], segs=10, samples=2, mat_idx=2)
# Brass decorative rivets along the top paddle edge
for bx, by, bz in ((-0.072, 0.02, 0.086), (0.072, 0.02, 0.086), (-0.068, -0.08, 0.116), (0.068, -0.08, 0.116)):
    add_sphere(bm, uv_layer, (bx, by, bz), 0.007, segs=6, rings=4, mat_idx=3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="forge_bellows",
        materials=[
            {"name": "tp_bel_wood",    "rgba": [0.38, 0.23, 0.12, 1.0], "roughness": 0.76},
            {"name": "tp_bel_leather", "rgba": [0.24, 0.14, 0.09, 1.0], "roughness": 0.85, "tint": [0.32, 0.20, 0.14]},
            {"name": "tp_bel_iron",    "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.88},
            {"name": "tp_bel_brass",   "rgba": [0.80, 0.62, 0.24, 1.0], "roughness": 0.32, "metallic": 0.88},
        ],
        donor_map={
            "tp_bel_wood":    "wood_dark",
            "tp_bel_leather": "wood_dark",
            "tp_bel_iron":    "iron_forged",
            "tp_bel_brass":   "gold_band",
        },
        size_units=62,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
