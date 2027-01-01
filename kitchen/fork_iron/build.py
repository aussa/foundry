from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Forged two-prong iron roasting fork lying flat along X with looped hanging handle
add_tube(bm, uv_layer, [(-0.155, 0.0, 0.008), (-0.050, 0.0, 0.008), (0.045, 0.0, 0.008)], (0.004, 0.005), segs=6, samples=8, mat_idx=0)
# Two curved tapered prongs extending +X
for sy in (-1.0, 1.0):
    add_tube(bm, uv_layer, [
        (0.042, 0.0, 0.008),
        (0.068, sy * 0.016, 0.008),
        (0.118, sy * 0.016, 0.008),
        (0.158, sy * 0.015, 0.008),
    ], [0.0045, 0.004, 0.003, 0.0012], segs=5, samples=8, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="fork_iron",
        materials=[
            {"name": "tp_fork_iron", "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.40, "metallic": 0.86},
        ],
        donor_map={"tp_fork_iron": "iron_forged"},
        size_units=32,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
