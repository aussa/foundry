from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carpenter's wooden smoothing plane: hardwood block body, curved rear tote handle, front wooden knob, angled steel blade & wooden wedge
# Main wooden body block (0.068w x 0.24d x 0.056h)
add_box(bm, uv_layer, (0.068, 0.240, 0.056), (0.0, 0.0, 0.028), mat_idx=0, bevel=0.004, uv_scale=3.0)
# Curved rear tote handle at y = -0.085
add_tube(bm, uv_layer, [(0.0, -0.065, 0.052), (0.0, -0.095, 0.095), (0.0, -0.115, 0.130)], [0.014, 0.013, 0.011], segs=8, samples=4, mat_idx=1)
# Front turned wooden knob at y = +0.085
add_lathe(bm, uv_layer, [(0.002, 0.052), (0.012, 0.052), (0.010, 0.068), (0.018, 0.086), (0.012, 0.098), (0.002, 0.100)], segs=10, mat_idx=1, center=(0.0, 0.085, 0.0))
# Angled steel plane iron blade emerging from the throat at 45 deg
add_tube(bm, uv_layer, [(0.0, 0.015, 0.025), (0.0, -0.045, 0.105)], (0.003, 0.024), segs=6, samples=2, mat_idx=2)
# Wooden wedge locking the blade
add_tube(bm, uv_layer, [(0.0, 0.022, 0.036), (0.0, -0.025, 0.096)], (0.006, 0.022), segs=6, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wood_plane",
        materials=[
            {"name": "tp_plane_body",  "rgba": [0.46, 0.28, 0.15, 1.0], "roughness": 0.70},
            {"name": "tp_plane_dark",  "rgba": [0.30, 0.17, 0.09, 1.0], "roughness": 0.68},
            {"name": "tp_plane_steel", "rgba": [0.56, 0.58, 0.62, 1.0], "roughness": 0.28, "metallic": 0.90},
        ],
        donor_map={
            "tp_plane_body":  "wood_plank",
            "tp_plane_dark":  "wood_dark",
            "tp_plane_steel": "iron_forged",
        },
        size_units=25,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
