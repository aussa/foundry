from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall-mounted forged iron horse hitching ring: circular beveled iron rosette wall plate, staple eye bolt, and heavy hanging iron ring
cz = 0.14
# 1. Circular forged iron mounting plate flush against wall (+Y)
add_tube(bm, uv_layer, [(0.0, 0.0, cz), (0.0, -0.022, cz)], 0.075, segs=12, samples=2, mat_idx=0)
# Projecting staple eye loop on front (-Y)
add_tube(bm, uv_layer, [(0.0, -0.020, cz), (0.0, -0.055, cz)], 0.016, segs=8, samples=2, mat_idx=0)
# 2. Heavy forged iron hitching ring hanging straight down under gravity from the eye bolt
r_ring = 0.075
ring_pts = [(math.cos(2 * math.pi * i / 18) * r_ring, -0.050, cz - r_ring + math.sin(2 * math.pi * i / 18) * r_ring) for i in range(19)]
add_tube(bm, uv_layer, ring_pts, 0.013, segs=8, samples=18, mat_idx=0, cap_start=False, cap_end=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="hitching_ring",
        materials=[
            {"name": "tp_hitch_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_hitch_iron": "iron_forged",
        },
        size_units=24,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
