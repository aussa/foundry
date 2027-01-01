from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Folded parchment envelope lying flat with triangular flap seam lines and a raised crimson wax seal stamp
# Envelope body
add_box(bm, uv_layer, (0.200, 0.135, 0.008), (0.0, 0.0, 0.004), mat_idx=0, uv_scale=4.0)

# Raised triangular flap fold ridges from top corners to center seal
add_tube(bm, uv_layer, [(-0.098, 0.066, 0.0085), (0.0, -0.004, 0.0095)], 0.0018, segs=5, samples=3, mat_idx=1)
add_tube(bm, uv_layer, [( 0.098, 0.066, 0.0085), (0.0, -0.004, 0.0095)], 0.0018, segs=5, samples=3, mat_idx=1)
# Bottom diagonal fold seams
add_tube(bm, uv_layer, [(-0.098, -0.066, 0.0082), (-0.014, -0.008, 0.0085)], 0.0014, segs=5, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [( 0.098, -0.066, 0.0082), ( 0.014, -0.008, 0.0085)], 0.0014, segs=5, samples=2, mat_idx=1)

# Crimson wax seal disk + raised outer rim ring at the flap tip
wax_prof = [(0.002, 0.008), (0.018, 0.008), (0.019, 0.011), (0.016, 0.0135), (0.012, 0.012), (0.002, 0.012)]
rings = add_lathe(bm, uv_layer, wax_prof, segs=14, mat_fn=2)
for r in rings:
    for v in r:
        v.co.y -= 0.004
'''


def build():
    build_asset(
        out_dir=HERE,
        name="letter_sealed",
        materials=[
            {"name": "tp_let_paper", "rgba": [0.87, 0.80, 0.66, 1.0], "roughness": 0.84, "tint": [0.94, 0.88, 0.75]},
            {"name": "tp_let_fold",  "rgba": [0.70, 0.62, 0.48, 1.0], "roughness": 0.88, "tint": [0.76, 0.68, 0.54]},
            {"name": "tp_let_wax",   "rgba": [0.64, 0.10, 0.10, 1.0], "roughness": 0.38, "tint": [0.78, 0.14, 0.12]},
        ],
        donor_map={
            "tp_let_paper": "ceramic_cream",
            "tp_let_fold":  "ceramic_cream",
            "tp_let_wax":   "ceramic_cream",
        },
        size_units=20,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
