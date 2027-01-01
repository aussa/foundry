from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rustic turned wooden dinner plate with shallow recessed center well and beveled rim
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.088, 0.000), (0.118, 0.010), (0.132, 0.022), (0.130, 0.026)],
    wall_thickness=0.010, floor_z=0.012, segs=22, mat_fn=0, u_fn=2.0,
)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="plate_wood",
        materials=[
            {"name": "tp_pwood_body", "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.78, "wrap": "mirror"},
        ],
        donor_map={"tp_pwood_body": "wood_dark"},
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
