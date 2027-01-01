from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Lidded stone/bronze funerary urn with pedestal base, fluted belly, ornate bronze collar, and finial lid
PROF = [
    (0.095, 0.000, 0), (0.102, 0.022, 0), (0.068, 0.055, 0), (0.118, 0.140, 0),
    (0.148, 0.250, 0), (0.142, 0.340, 1), (0.110, 0.400, 0), (0.095, 0.435, 0),
    (0.112, 0.450, 1), (0.092, 0.495, 0), (0.032, 0.525, 1), (0.022, 0.560, 1), (0.006, 0.580, 1),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in PROF], segs=20, mat_fn=lambda i: PROF[i][2], u_fn=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="urn",
        materials=[
            {"name": "tp_urn_stone",  "rgba": [0.46, 0.45, 0.44, 1.0], "roughness": 0.78, "wrap": "mirror"},
            {"name": "tp_urn_bronze", "rgba": [0.64, 0.48, 0.24, 1.0], "roughness": 0.34, "metallic": 0.80},
        ],
        donor_map={
            "tp_urn_stone":  "stone_dark",
            "tp_urn_bronze": "gold_band",
        },
        size_units=58,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
