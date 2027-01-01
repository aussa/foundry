from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Woven wicker basket with deterministic gravity-settled eggs resting naturally on the basket floor
from mathutils import Euler

add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.088, 0.000), (0.105, 0.025), (0.128, 0.075), (0.138, 0.118), (0.144, 0.126)],
    wall_thickness=0.012, floor_z=0.022, segs=18, mat_fn=0, u_fn=3.0,
)

# Arched wicker handle
h_pts = [(-0.136 * math.cos(math.pi * i / 10), 0.0, 0.122 + 0.145 * math.sin(math.pi * i / 10)) for i in range(11)]
add_tube(bm, uv_layer, h_pts, 0.009, segs=6, samples=11, mat_idx=0)

# Settle 9 eggs naturally inside the basket with gravity & randomized natural tilt
wall_r = lambda z: 0.086 + 0.042 * max(0.0, min(1.0, (z - 0.022) / 0.104))
eggs, rng = settle_spheres(9, (0.023, 0.026), floor_z=0.022, wall_r_fn=wall_r, seed=17, spread=0.065, layer_step=0.036, overlap=0.98)

for p, r in eggs:
    # Eggs lie mostly on their sides/tilted naturally
    rot = Euler((rng.uniform(0.6, 1.4), rng.uniform(-0.4, 0.4), rng.uniform(0, 6.28)), "XYZ").to_matrix()
    add_sphere(bm, uv_layer, p, r, segs=10, rings=5, scale=(0.95, 0.95, 1.24), rot=rot, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="egg_basket",
        materials=[
            {"name": "tp_ebasket_wicker", "rgba": [0.64, 0.46, 0.24, 1.0], "roughness": 0.84},
            {"name": "tp_ebasket_egg",    "rgba": [0.94, 0.90, 0.82, 1.0], "roughness": 0.45},
        ],
        donor_map={
            "tp_ebasket_wicker": "wicker_woven",
            "tp_ebasket_egg":    "ceramic_cream",
        },
        size_units=28,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
