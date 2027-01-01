from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall slightly transparent dark-green glass wine bottle with visible dark purple wine liquid inside
PROFILE = [
    (0.036, 0.000, 0), (0.042, 0.008, 0), (0.042, 0.182, 0),
    (0.026, 0.218, 0), (0.015, 0.245, 0), (0.015, 0.292, 0),
    (0.018, 0.298, 0), (0.018, 0.308, 0), (0.014, 0.310, 2),
    (0.014, 0.324, 2), (0.011, 0.326, 2),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in PROFILE], segs=18, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)

# Parchment label band wrapped around the bottle body
add_lathe(bm, uv_layer, [(0.0426, 0.068), (0.0426, 0.146)], segs=18, mat_fn=1, u_fn=2.0)

# Dark purple wine liquid filling the bottle up to the shoulder
add_lathe(bm, uv_layer, [(0.037, 0.006), (0.038, 0.175), (0.033, 0.196)], segs=16, mat_fn=3, u_fn=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wine_bottle",
        materials=[
            {"name": "tp_wbottle_glass", "rgba": [0.14, 0.30, 0.16, 1.0], "roughness": 0.08, "alpha": 0.52, "ior": 1.50, "wrap": "mirror"},
            {"name": "tp_wbottle_label", "rgba": [0.90, 0.84, 0.70, 1.0], "roughness": 0.82, "wrap": "clamp"},
            {"name": "tp_wbottle_cork",  "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.88, "wrap": "mirror"},
            {"name": "tp_wbottle_wine",  "rgba": [0.22, 0.04, 0.18, 1.0], "roughness": 0.18, "tint": [0.30, 0.04, 0.26]},
        ],
        donor_map={
            "tp_wbottle_glass": "moss_green",
            "tp_wbottle_label": "ceramic_cream",
            "tp_wbottle_cork":  "wood_dark",
            "tp_wbottle_wine":  "ceramic_cream",
        },
        size_units=33,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
