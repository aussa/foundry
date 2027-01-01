from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Large cast-bronze church/clocktower bell (1.15m tall): genuinely hollow flared bronze bell body with raised decorative bands,
# internal hanging bronze clapper, and heavy iron-strapped timber headstock yoke on top
# 1. Genuinely hollow flared cast-bronze bell (z = 0.0..0.82, open at the bottom!)
bell_outer = [
    (0.46, 0.00),
    (0.42, 0.08),
    (0.32, 0.24),
    (0.26, 0.56),
    (0.22, 0.74),
    (0.14, 0.82),
]
# Note: bell is open at bottom, closed at top -> flip profile or use add_hollow_lathe upside down!
# Build outer wall + bottom lip + inner cavity up to z = 0.74
bell_full = [
    (0.002, 0.82), (0.14, 0.82), (0.22, 0.74), (0.26, 0.56), (0.32, 0.24), (0.42, 0.08), (0.46, 0.00),
    (0.41, 0.00), (0.37, 0.08), (0.27, 0.24), (0.21, 0.56), (0.17, 0.72), (0.002, 0.74),
]
add_lathe(bm, uv_layer, bell_full, segs=20, mat_idx=0)

# 2. Internal bronze clapper hanging from inside crown (z = 0.74 down to z = 0.04)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.74), (0.0, 0.0, 0.10)], 0.022, segs=8, samples=2, mat_idx=1)
add_sphere(bm, uv_layer, (0.0, 0.0, 0.08), 0.068, segs=10, rings=6, mat_idx=1)

# 3. Heavy timber headstock yoke & forged iron mounting straps on top (z = 0.82..1.08)
add_box(bm, uv_layer, (1.10, 0.24, 0.22), (0.0, 0.0, 0.94), mat_idx=2, bevel=0.012, uv_scale=1.8)
for sx in (-0.18, 0.18):
    add_box(bm, uv_layer, (0.05, 0.26, 0.26), (sx, 0.0, 0.94), mat_idx=1, uv_scale=3.0)
# Iron pivot gudgeon pins at both ends of the headstock
add_tube(bm, uv_layer, [(-0.66, 0.0, 0.94), (0.66, 0.0, 0.94)], 0.036, segs=10, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bell_tower_bell",
        materials=[
            {"name": "tp_bell_bronze", "rgba": [0.64, 0.50, 0.24, 1.0], "roughness": 0.34, "metallic": 0.90, "tint": [0.76, 0.60, 0.30]},
            {"name": "tp_bell_iron",   "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
            {"name": "tp_bell_wood",   "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.80},
        ],
        donor_map={
            "tp_bell_bronze": "gold_ornate",
            "tp_bell_iron":   "iron_forged",
            "tp_bell_wood":   "wood_dark",
        },
        size_units=132,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
