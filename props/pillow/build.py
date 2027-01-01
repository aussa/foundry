from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Plump stuffed fabric cushion with 4 gold corner tassels snugly attached right at the 4 corners (zero floating!)
add_sphere(bm, uv_layer, (0.0, 0.0, 0.075), 0.195, segs=16, rings=8, scale=(1.15, 0.92, 0.38), mat_idx=0)
# 4 small gold corner tassels embedded snugly into the pillow's curved rim
for a_deg in (40, 140, 220, 320):
    a = math.radians(a_deg)
    tx = 0.216 * math.cos(a)
    ty = 0.172 * math.sin(a)
    add_sphere(bm, uv_layer, (tx, ty, 0.072), 0.015, segs=6, rings=4, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pillow",
        materials=[
            {"name": "tp_pillow_cloth", "rgba": [0.72, 0.24, 0.22, 1.0], "roughness": 0.88, "tint": [0.78, 0.26, 0.24], "wrap": "mirror"},
            {"name": "tp_pillow_gold",  "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.50},
        ],
        donor_map={
            "tp_pillow_cloth": "ceramic_cream",
            "tp_pillow_gold":  "gold_ornate",
        },
        size_units=45,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
