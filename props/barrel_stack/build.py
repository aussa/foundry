from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Batched cluster of 3 iron-banded wooden tavern barrels (2 upright, 1 resting atop)
def add_barrel(cx, cy, cz):
    prof = [
        (0.24, 0.00, 0), (0.28, 0.12, 1), (0.29, 0.16, 1), (0.28, 0.18, 0),
        (0.31, 0.40, 0), (0.28, 0.62, 1), (0.29, 0.66, 1), (0.28, 0.68, 0), (0.24, 0.80, 0),
    ]
    rings = [[bm.verts.new((cx + r * math.cos(2 * math.pi * k / 14), cy + r * math.sin(2 * math.pi * k / 14), cz + z)) for k in range(14)] for r, z, _ in prof]
    connect_rings(bm, uv_layer, rings, mat_fn=lambda i: prof[i][2], u_fn=2.0)
    cap_ring(bm, uv_layer, rings[0], 0, flip=True)
    cap_ring(bm, uv_layer, rings[-1], 0)

add_barrel(-0.32,  0.00, 0.00)
add_barrel( 0.32,  0.05, 0.00)
add_barrel( 0.00, -0.44, 0.00)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="barrel_stack",
        materials=[
            {"name": "tp_bstack_wood", "rgba": [0.48, 0.30, 0.14, 1.0], "roughness": 0.82},
            {"name": "tp_bstack_iron", "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
        ],
        donor_map={
            "tp_bstack_wood": "wood_dark",
            "tp_bstack_iron": "iron_forged",
        },
        size_units=126,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
