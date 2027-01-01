from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Smooth oval-rounded lavender-cream soap bar with a carved recessed oval stamp on top
add_sphere(bm, uv_layer, (0.0, 0.0, 0.016), 0.048, segs=18, rings=8, scale=(1.15, 0.72, 0.34), mat_idx=0)
# Carved raised oval emblem ring on top face
add_lathe(bm, uv_layer, [(0.022, 0.030), (0.024, 0.032), (0.020, 0.032)], segs=16, mat_fn=1, scale_y=0.65, cap_bot=False, cap_top=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="soap_bar",
        materials=[
            {"name": "tp_soap_body",  "rgba": [0.92, 0.80, 0.86, 1.0], "roughness": 0.42, "tint": [0.94, 0.78, 0.86]},
            {"name": "tp_soap_stamp", "rgba": [0.80, 0.66, 0.74, 1.0], "roughness": 0.50, "tint": [0.82, 0.64, 0.74]},
        ],
        donor_map={
            "tp_soap_body":  "ceramic_cream",
            "tp_soap_stamp": "ceramic_cream",
        },
        size_units=11,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
