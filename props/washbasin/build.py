from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wide hollow wooden wash tub with twin iron bands and raised side grip ears
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.215, 0.000), (0.235, 0.080), (0.260, 0.195), (0.272, 0.260)],
    wall_thickness=0.016, floor_z=0.022, segs=22, mat_fn=0, u_fn=3.0,
)
# Two iron hoops (open bands)
add_lathe(bm, uv_layer, [(0.232, 0.065), (0.238, 0.068), (0.242, 0.095), (0.236, 0.098)], segs=22, mat_fn=1, u_fn=3.0, cap_bot=False, cap_top=False)
add_lathe(bm, uv_layer, [(0.258, 0.185), (0.264, 0.188), (0.268, 0.215), (0.262, 0.218)], segs=22, mat_fn=1, u_fn=3.0, cap_bot=False, cap_top=False)
# Twin raised side grip ears
for sx in (1.0, -1.0):
    add_box(bm, uv_layer, (0.022, 0.088, 0.065), (sx * 0.268, 0.0, 0.285), mat_idx=0, bevel=0.004, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="washbasin",
        materials=[
            {"name": "tp_wbasin_wood", "rgba": [0.50, 0.32, 0.16, 1.0], "roughness": 0.80, "wrap": "mirror"},
            {"name": "tp_wbasin_iron", "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
        ],
        donor_map={
            "tp_wbasin_wood": "wood_dark",
            "tp_wbasin_iron": "iron_forged",
        },
        size_units=56,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
