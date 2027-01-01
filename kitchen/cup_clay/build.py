from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Simple hollow terracotta clay tumbler with subtle hand-thrown ridges
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.036, 0.000), (0.042, 0.028), (0.045, 0.068), (0.046, 0.104), (0.044, 0.112)],
    wall_thickness=0.006, floor_z=0.012, segs=18, mat_fn=0, u_fn=2.0,
)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cup_clay",
        materials=[
            {"name": "tp_cclay_body", "rgba": [0.74, 0.42, 0.26, 1.0], "roughness": 0.78, "tint": [0.82, 0.48, 0.30], "wrap": "mirror"},
        ],
        donor_map={"tp_cclay_body": "ceramic_cream"},
        size_units=11,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
