from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall glazed terracotta pouring jug: hollow body, slender neck, pinched pouring lip, and curved handle
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.056, 0.000), (0.074, 0.038), (0.084, 0.105), (0.074, 0.175), (0.046, 0.225), (0.048, 0.268), (0.058, 0.285)],
    wall_thickness=0.008, floor_z=0.018, segs=18, mat_fn=0, u_fn=2.0,
)
# Curved handle on -X side
add_tube(bm, uv_layer, [(-0.046, 0.0, 0.258), (-0.102, 0.0, 0.260), (-0.118, 0.0, 0.195), (-0.105, 0.0, 0.128), (-0.076, 0.0, 0.110)], (0.007, 0.010), segs=6, samples=12, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pitcher",
        materials=[
            {"name": "tp_pitcher_clay", "rgba": [0.68, 0.44, 0.28, 1.0], "roughness": 0.48, "tint": [0.78, 0.54, 0.36], "wrap": "mirror"},
        ],
        donor_map={"tp_pitcher_clay": "ceramic_cream"},
        size_units=29,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
