from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Long-handled iron/pewter soup ladle: hollow hemispherical cup with curved hooked handle
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.018, 0.000), (0.038, 0.012), (0.048, 0.036), (0.048, 0.048)],
    wall_thickness=0.004, floor_z=0.006, segs=16, mat_fn=0, u_fn=2.0,
)
# Long curved handle rising up and back from +X rim with hanging hook at the top
add_tube(bm, uv_layer, [
    (0.046, 0.0, 0.042), (0.088, 0.0, 0.095), (0.148, 0.0, 0.175),
    (0.205, 0.0, 0.245), (0.224, 0.0, 0.262), (0.236, 0.0, 0.252),
], (0.0045, 0.0075), segs=6, samples=14, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="ladle",
        materials=[
            {"name": "tp_ladle_iron", "rgba": [0.34, 0.35, 0.38, 1.0], "roughness": 0.36, "metallic": 0.86},
        ],
        donor_map={"tp_ladle_iron": "iron_forged"},
        size_units=30,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
