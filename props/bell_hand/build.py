from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Brass handbell with genuinely HOLLOW bell skirt, real hanging clapper rod + ball inside, and turned wooden handle
# Hollow brass bell shell (outer + inner bell cavity, open at bottom z=0.0!)
BELL_OUT = [(0.050, 0.000), (0.044, 0.014), (0.032, 0.044), (0.026, 0.072), (0.012, 0.088)]
BELL_IN  = [(0.010, 0.080), (0.022, 0.068), (0.028, 0.042), (0.039, 0.014), (0.044, 0.000)]
add_lathe(bm, uv_layer, BELL_OUT + BELL_IN + [BELL_OUT[0]], segs=18, mat_fn=0, u_fn=2.0, cap_bot=False, cap_top=False)

# Real hanging brass clapper rod + clapper ball suspended inside the hollow bell
add_tube(bm, uv_layer, [(0.0, 0.0, 0.082), (0.0, 0.0, 0.018)], 0.0028, segs=6, samples=2, mat_idx=0)
add_sphere(bm, uv_layer, (0.0, 0.0, 0.016), 0.009, segs=8, rings=4, mat_idx=0)

# Turned wooden handle on top
add_lathe(bm, uv_layer, [(0.010, 0.088), (0.014, 0.135), (0.016, 0.168), (0.008, 0.180)], segs=14, mat_fn=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bell_hand",
        materials=[
            {"name": "tp_bell_brass", "rgba": [0.82, 0.64, 0.22, 1.0], "roughness": 0.24, "metallic": 0.90},
            {"name": "tp_bell_wood",  "rgba": [0.42, 0.24, 0.12, 1.0], "roughness": 0.72},
        ],
        donor_map={
            "tp_bell_brass": "gold_ornate",
            "tp_bell_wood":  "wood_dark",
        },
        size_units=18,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
