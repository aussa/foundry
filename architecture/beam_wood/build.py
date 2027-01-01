from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy hewn structural ceiling/support timber beam (2.40 long x 0.22w x 0.26h) with chamfered edges and forged iron strap collars
add_box(bm, uv_layer, (2.40, 0.22, 0.26), (0.0, 0.0, 0.13), mat_idx=0, bevel=0.014, uv_scale=1.2)
# 3 forged iron reinforcement strap bands wrapping the beam (ends & center)
for sx in (-1.04, 0.0, 1.04):
    add_box(bm, uv_layer, (0.075, 0.236, 0.276), (sx, 0.0, 0.13), mat_idx=1, bevel=0.004, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="beam_wood",
        materials=[
            {"name": "tp_beam_wood", "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_beam_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.86},
        ],
        donor_map={
            "tp_beam_wood": "wood_dark",
            "tp_beam_iron": "iron_forged",
        },
        size_units=240,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
