from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Lush layered green cabbage head using add_leaf_shell()
HEART_PROF = [
    (0.022, 0.000), (0.064, 0.016), (0.092, 0.056), (0.098, 0.102),
    (0.088, 0.146), (0.060, 0.178), (0.022, 0.190),
]
add_lathe(bm, uv_layer, HEART_PROF, segs=18, mat_fn=0, u_fn=2.0)

for i in range(4):
    add_leaf_shell(bm, uv_layer, i * 90 + 15, r_base=0.104, z_bot=0.012, z_top=0.186, flare=0.014, span_deg=105, ruffle=0.005, mat_idx=0)
for i in range(5):
    add_leaf_shell(bm, uv_layer, i * 72 + 45, r_base=0.112, z_bot=0.012, z_top=0.172, flare=0.032, span_deg=92, ruffle=0.006, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cabbage",
        materials=[
            {"name": "tp_cabbage_heart", "rgba": [0.56, 0.74, 0.34, 1.0], "roughness": 0.62},
            {"name": "tp_cabbage_leaf",  "rgba": [0.24, 0.52, 0.20, 1.0], "roughness": 0.68},
        ],
        donor_map={
            "tp_cabbage_heart": "moss_green",
            "tp_cabbage_leaf":  "moss_green",
        },
        size_units=22,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
