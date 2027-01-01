from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Turned wooden bowl using add_hollow_lathe() with deterministic gravity-settled berries via settle_spheres()
from mathutils import Euler

add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.056, 0.000), (0.072, 0.010), (0.092, 0.036), (0.098, 0.068), (0.096, 0.076)],
    wall_thickness=0.010, floor_z=0.036, segs=18, mat_fn=0, u_fn=2.0,
)

wall_r = lambda z: 0.066 + 0.020 * max(0.0, min(1.0, (z - 0.036) / 0.040))
berries, rng = settle_spheres(30, (0.0115, 0.0145), floor_z=0.036, wall_r_fn=wall_r, seed=42, spread=0.058)

for p, r in berries:
    rot = Euler((rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28)), "XYZ").to_matrix()
    sc = (rng.uniform(0.92, 1.08), rng.uniform(0.92, 1.08), rng.uniform(0.86, 1.04))
    add_sphere(bm, uv_layer, p, r, segs=8, rings=5, scale=sc, rot=rot, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="berry_bowl",
        materials=[
            {"name": "tp_bbowl_wood",  "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_bbowl_berry", "rgba": [0.72, 0.14, 0.20, 1.0], "roughness": 0.32},
        ],
        donor_map={
            "tp_bbowl_wood":  "wood_dark",
            "tp_bbowl_berry": "berry_red",
        },
        size_units=20,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
