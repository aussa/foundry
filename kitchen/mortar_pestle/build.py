from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy carved stone grinding mortar bowl with stone pestle resting diagonally inside
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.056, 0.000), (0.068, 0.016), (0.082, 0.056), (0.088, 0.098), (0.084, 0.108)],
    wall_thickness=0.018, floor_z=0.028, segs=18, mat_fn=0, u_fn=2.0,
)
# Stone pestle resting diagonally from inner floor up over the +X rim
add_tube(bm, uv_layer, [(-0.020, 0.0, 0.044), (0.025, 0.0, 0.095), (0.075, 0.0, 0.155)], [0.020, 0.014, 0.018], segs=10, samples=6, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mortar_pestle",
        materials=[
            {"name": "tp_mortar_stone", "rgba": [0.54, 0.52, 0.48, 1.0], "roughness": 0.86, "wrap": "mirror"},
        ],
        donor_map={"tp_mortar_stone": "stone_dark"},
        size_units=18,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
