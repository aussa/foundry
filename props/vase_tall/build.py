from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Slender hollow floor vase with tiered pedestal foot, tall graceful body, and flared gold rim
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[
        (0.110, 0.000), (0.118, 0.025), (0.088, 0.065), (0.125, 0.220),
        (0.158, 0.440), (0.146, 0.620), (0.092, 0.740), (0.082, 0.840), (0.112, 0.900),
    ],
    wall_thickness=0.012, floor_z=0.045, segs=20, mat_fn=0, u_fn=2.0,
)
# Decorative gold neck & shoulder bands (open rings)
add_lathe(bm, uv_layer, [(0.159, 0.430), (0.163, 0.450), (0.158, 0.470)], segs=20, mat_fn=1, u_fn=3.0, cap_bot=False, cap_top=False)
add_lathe(bm, uv_layer, [(0.084, 0.820), (0.088, 0.835), (0.084, 0.850)], segs=20, mat_fn=1, u_fn=3.0, cap_bot=False, cap_top=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="vase_tall",
        materials=[
            {"name": "tp_vtall_body", "rgba": [0.76, 0.68, 0.58, 1.0], "roughness": 0.42, "tint": [0.84, 0.74, 0.62], "wrap": "mirror"},
            {"name": "tp_vtall_gold", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.85},
        ],
        donor_map={
            "tp_vtall_body": "ceramic_cream",
            "tp_vtall_gold": "gold_ornate",
        },
        size_units=90,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
