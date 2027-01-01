from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden rocking chair with twin curved rocker runners, 4 legs, slatted spindle backrest, and armrests
for sx in (-0.25, 0.25):
    # Curved wooden rocker runner along Y (touching floor z=0.0 at y=0)
    r_pts = [(sx, y, 0.022 + 0.16 * (y / 0.44) ** 2) for y in (-0.42, -0.28, -0.14, 0.0, 0.14, 0.28, 0.42)]
    add_tube(bm, uv_layer, r_pts, (0.016, 0.022), segs=6, samples=11, mat_idx=0)
    # Front & rear legs rising from runner to seat
    add_tube(bm, uv_layer, [(sx, -0.22, 0.062), (sx, -0.22, 0.660)], 0.020, segs=8, samples=3, mat_idx=0)
    add_tube(bm, uv_layer, [(sx,  0.22, 0.062), (sx,  0.26, 0.980)], 0.020, segs=8, samples=4, mat_idx=0)
    # Armrest
    add_box(bm, uv_layer, (0.052, 0.500, 0.032), (sx, 0.02, 0.665), mat_idx=0, bevel=0.005, uv_scale=2.0)

# Contoured wooden seat + top rail + 4 vertical backrest spindles
add_box(bm, uv_layer, (0.540, 0.480, 0.042), (0.0, 0.00, 0.440), mat_idx=1, bevel=0.008, uv_scale=2.0)
add_box(bm, uv_layer, (0.560, 0.045, 0.075), (0.0, 0.26, 0.960), mat_idx=0, bevel=0.006, uv_scale=2.0)
for bx in (-0.15, -0.05, 0.05, 0.15):
    add_tube(bm, uv_layer, [(bx, 0.22, 0.455), (bx, 0.26, 0.945)], 0.011, segs=6, samples=3, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rocking_chair",
        materials=[
            {"name": "tp_rchair_frame", "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_rchair_seat",  "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.74},
        ],
        donor_map={
            "tp_rchair_frame": "wood_dark",
            "tp_rchair_seat":  "wood_plank",
        },
        size_units=100,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
