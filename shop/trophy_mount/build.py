from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall-mounted Twilight Princess "Lord Bullbo" (Bulblin Boar) trophy head flush against a carved dark-wood shield plaque (facing -Y)
# Nothing pokes through the back (+Y) and the neck base sits flush & sealed against the front face (y = 0.0) of the plaque!
cz = 0.28
# 1. Carved dark-wood shield plaque against the wall (y = 0.0 to +0.032)
add_box(bm, uv_layer, (0.32, 0.028, 0.36), (0.0, 0.014, cz), mat_idx=0, uv_scale=2.5)
add_box(bm, uv_layer, (0.22, 0.028, 0.09), (0.0, 0.014, cz - 0.20), mat_idx=0, uv_scale=2.5)
add_box(bm, uv_layer, (0.335, 0.012, 0.375), (0.0, 0.026, cz), mat_idx=4, uv_scale=3.0)

# 2. Broad Bulblin Boar neck starting strictly horizontal & embedded 2mm into front of 28mm plaque (100% flush, zero gap below, zero back poke-through!)
add_tube(bm, uv_layer, [(0.0, 0.002, cz + 0.005), (0.0, -0.085, cz + 0.005), (0.0, -0.155, cz + 0.020)], [0.108, 0.094, 0.082], segs=12, samples=3, mat_idx=1)
# Heavy brow ridge & cranium
add_sphere(bm, uv_layer, (0.0, -0.150, cz + 0.055), 0.082, segs=12, rings=6, scale=(1.05, 1.0, 0.85), mat_idx=1)
# Dark bristled mane crest starting flush at plaque (y = -0.002)
add_tube(bm, uv_layer, [(0.0, -0.002, cz + 0.100), (0.0, -0.095, cz + 0.125), (0.0, -0.175, cz + 0.105)], [0.024, 0.028, 0.018], segs=6, samples=3, mat_idx=0)

# Broad flat boar snout extending forward (-Y) with disc-shaped nose pad
add_tube(bm, uv_layer, [(0.0, -0.175, cz + 0.010), (0.0, -0.270, cz - 0.012)], [0.062, 0.044], segs=10, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, -0.267, cz - 0.012), (0.0, -0.283, cz - 0.015)], (0.042, 0.032), segs=10, samples=2, mat_idx=3)
for sx in (-0.016, 0.016):
    add_sphere(bm, uv_layer, (sx, -0.283, cz - 0.014), 0.007, segs=6, rings=4, mat_idx=0)

# Lower jaw tightly joined to neck & snout
add_tube(bm, uv_layer, [(0.0, -0.150, cz - 0.038), (0.0, -0.240, cz - 0.050)], [0.048, 0.030], segs=8, samples=2, mat_idx=1)

# 2 fierce golden eyes under the brow
for sx in (-0.056, 0.056):
    add_sphere(bm, uv_layer, (sx, -0.200, cz + 0.058), 0.012, segs=8, rings=5, mat_idx=4)

# 2 pointed boar ears anchored firmly inside the cranium and sweeping outward
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.048, -0.135, cz + 0.078), (sx * 0.130, -0.115, cz + 0.145)], [0.022, 0.007], segs=6, samples=2, mat_idx=1)

# 3. Iconic huge curved ivory tusks sweeping outward and upward from the lower jaw!
for sx in (-1.0, 1.0):
    tusk_pts = [
        (sx * 0.038, -0.220, cz - 0.040),
        (sx * 0.088, -0.250, cz - 0.025),
        (sx * 0.125, -0.260, cz + 0.035),
        (sx * 0.115, -0.250, cz + 0.105),
    ]
    add_tube(bm, uv_layer, tusk_pts, [0.016, 0.014, 0.010, 0.003], segs=8, samples=4, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="trophy_mount",
        materials=[
            {"name": "tp_troph_wood",  "rgba": [0.24, 0.14, 0.08, 1.0], "roughness": 0.75},
            {"name": "tp_troph_boar",  "rgba": [0.34, 0.24, 0.18, 1.0], "roughness": 0.88, "tint": [0.42, 0.30, 0.22]},
            {"name": "tp_troph_tusk",  "rgba": [0.88, 0.82, 0.66, 1.0], "roughness": 0.50, "tint": [0.94, 0.88, 0.72]},
            {"name": "tp_troph_snout", "rgba": [0.54, 0.36, 0.32, 1.0], "roughness": 0.72, "tint": [0.64, 0.44, 0.38]},
            {"name": "tp_troph_gold",  "rgba": [0.82, 0.62, 0.20, 1.0], "roughness": 0.32, "metallic": 0.82},
        ],
        donor_map={
            "tp_troph_wood":  "wood_dark",
            "tp_troph_boar":  "wood_plank",
            "tp_troph_tusk":  "ceramic_cream",
            "tp_troph_snout": "ceramic_cream",
            "tp_troph_gold":  "gold_band",
        },
        size_units=62,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
