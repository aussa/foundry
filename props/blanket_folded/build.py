from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Realistic folded stack of 2 thick cozy wool blankets: each blanket has distinct folded cloth layers & rounded C-bends
def add_folded_blanket(z0, w, d, mat_idx):
    add_box(bm, uv_layer, (w, d, 0.022), (0.0, 0.0, z0 + 0.011), mat_idx=mat_idx, bevel=0.006, uv_scale=2.0)
    add_box(bm, uv_layer, (w, d, 0.022), (0.0, 0.0, z0 + 0.036), mat_idx=mat_idx, bevel=0.006, uv_scale=2.0)
    add_tube(bm, uv_layer, [(w * 0.5, -d * 0.48, z0 + 0.024), (w * 0.5, d * 0.48, z0 + 0.024)], 0.024, segs=8, samples=4, mat_idx=mat_idx)

add_folded_blanket(0.000, 0.440, 0.330, 0)
add_folded_blanket(0.048, 0.420, 0.315, 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="blanket_folded",
        materials=[
            {"name": "tp_blank_red",  "rgba": [0.58, 0.20, 0.18, 1.0], "roughness": 0.92, "tint": [0.66, 0.22, 0.20], "wrap": "mirror"},
            {"name": "tp_blank_blue", "rgba": [0.24, 0.34, 0.48, 1.0], "roughness": 0.92, "tint": [0.28, 0.38, 0.56], "wrap": "mirror"},
        ],
        donor_map={
            "tp_blank_red":  "ceramic_cream",
            "tp_blank_blue": "ceramic_cream",
        },
        size_units=47,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
