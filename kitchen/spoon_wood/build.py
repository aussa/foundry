from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved wooden cooking spoon lying flat along X: oval shallow spoon bowl + tapered handle
# Oval spoon bowl
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.012, 0.000), (0.024, 0.005), (0.028, 0.013)],
    wall_thickness=0.004, floor_z=0.004, segs=14, mat_fn=0, u_fn=2.0,
)
# Stretch bowl slightly along X to make it oval
for v in bm.verts:
    v.co.x = v.co.x * 1.45 - 0.105

# Tapered wooden handle extending +X
add_tube(bm, uv_layer, [(-0.070, 0.0, 0.012), (-0.010, 0.0, 0.014), (0.070, 0.0, 0.016), (0.145, 0.0, 0.015)], (0.0045, 0.0085), segs=6, samples=10, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="spoon_wood",
        materials=[
            {"name": "tp_spoon_wood", "rgba": [0.60, 0.42, 0.24, 1.0], "roughness": 0.78, "wrap": "mirror"},
        ],
        donor_map={"tp_spoon_wood": "wood_plank"},
        size_units=29,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
