from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Copper/brass kettle teapot with domed lid, knob, curved pouring spout, and rear handle
BODY = [
    (0.068, 0.000, 0), (0.095, 0.025, 0), (0.104, 0.068, 0), (0.092, 0.115, 0),
    (0.064, 0.145, 0), (0.056, 0.155, 1), (0.044, 0.172, 1), (0.012, 0.180, 1),
    (0.016, 0.194, 1), (0.006, 0.200, 1),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in BODY], segs=20, mat_fn=lambda i: BODY[i][2], u_fn=2.0)

# S-curved pouring spout on +X
add_tube(bm, uv_layer, [(0.088, 0.0, 0.062), (0.135, 0.0, 0.088), (0.158, 0.0, 0.142), (0.174, 0.0, 0.158)], [0.020, 0.015, 0.011, 0.009], segs=8, samples=10, mat_idx=0)

# Curved handle on -X
add_tube(bm, uv_layer, [(-0.068, 0.0, 0.136), (-0.128, 0.0, 0.144), (-0.148, 0.0, 0.098), (-0.132, 0.0, 0.050), (-0.092, 0.0, 0.042)], (0.007, 0.010), segs=6, samples=12, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="teapot",
        materials=[
            {"name": "tp_teapot_copper", "rgba": [0.78, 0.42, 0.22, 1.0], "roughness": 0.30, "metallic": 0.85, "tint": [0.92, 0.56, 0.34], "wrap": "mirror"},
            {"name": "tp_teapot_brass",  "rgba": [0.80, 0.62, 0.22, 1.0], "roughness": 0.28, "metallic": 0.85},
            {"name": "tp_teapot_handle", "rgba": [0.24, 0.24, 0.26, 1.0], "roughness": 0.50, "metallic": 0.75},
        ],
        donor_map={
            "tp_teapot_copper": "gold_ornate",
            "tp_teapot_brass":  "gold_ornate",
            "tp_teapot_handle": "iron_forged",
        },
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
