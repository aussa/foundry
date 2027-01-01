from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Small stoppered glass apothecary spice jar with warm saffron spice powder inside and cork stopper
PROFILE = [
    (0.028, 0.000, 0), (0.032, 0.006, 0), (0.032, 0.076, 0),
    (0.020, 0.092, 0), (0.024, 0.100, 0), (0.018, 0.102, 2),
    (0.019, 0.118, 2), (0.015, 0.122, 2),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in PROFILE], segs=16, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
# Warm golden spice powder inside the translucent glass jar
add_lathe(bm, uv_layer, [(0.027, 0.005), (0.028, 0.056), (0.024, 0.060)], segs=14, mat_fn=1, u_fn=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="spice_jar",
        materials=[
            {"name": "tp_sjar_glass", "rgba": [0.85, 0.90, 0.92, 1.0], "roughness": 0.08, "alpha": 0.34, "ior": 1.50},
            {"name": "tp_sjar_spice", "rgba": [0.86, 0.50, 0.14, 1.0], "roughness": 0.90, "tint": [0.92, 0.48, 0.14]},
            {"name": "tp_sjar_cork",  "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_sjar_glass": "glass_smooth",
            "tp_sjar_spice": "ceramic_cream",
            "tp_sjar_cork":  "wood_dark",
        },
        size_units=12,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
