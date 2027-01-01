from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Glazed ceramic bedside chamber pot: hollow rounded bowl with flared lip and curved side handle
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.072, 0.000), (0.098, 0.028), (0.112, 0.082), (0.104, 0.135), (0.122, 0.155)],
    wall_thickness=0.009, floor_z=0.014, segs=20, mat_fn=0, u_fn=2.0,
)
# Curved side handle extending deep into the ceramic wall at both ends (zero gap)
add_tube(bm, uv_layer, [(0.095, 0.0, 0.132), (0.152, 0.0, 0.132), (0.158, 0.0, 0.078), (0.098, 0.0, 0.056)], (0.008, 0.011), segs=6, samples=10, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chamber_pot",
        materials=[
            {"name": "tp_cpot_cer", "rgba": [0.92, 0.90, 0.84, 1.0], "roughness": 0.28, "wrap": "mirror"},
        ],
        donor_map={"tp_cpot_cer": "ceramic_cream"},
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
