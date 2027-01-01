from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Smooth tightly-wound coiled hemp rope: 3 concentric flat rings on the floor + 2 upper rings resting on top + loose tail
r_rope = 0.015
# Bottom 3 tight rings
for ring_r in (0.090, 0.120, 0.150):
    pts = [(ring_r * math.cos(2 * math.pi * i / 20), ring_r * math.sin(2 * math.pi * i / 20), r_rope) for i in range(21)]
    add_tube(bm, uv_layer, pts, r_rope, segs=7, samples=21, mat_idx=0, cap_start=False, cap_end=False)
# Upper 2 rings nestled in the grooves above
for ring_r in (0.105, 0.135):
    pts = [(ring_r * math.cos(2 * math.pi * i / 20), ring_r * math.sin(2 * math.pi * i / 20), r_rope * 2.75) for i in range(21)]
    add_tube(bm, uv_layer, pts, r_rope, segs=7, samples=21, mat_idx=0, cap_start=False, cap_end=False)
# Loose rope tail curving out onto the floor
add_tube(bm, uv_layer, [(0.150, 0.000, r_rope), (0.185, 0.045, r_rope), (0.215, 0.105, r_rope)], r_rope, segs=7, samples=6, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rope_coil",
        materials=[
            {"name": "tp_rcoil_hemp", "rgba": [0.72, 0.58, 0.36, 1.0], "roughness": 0.90, "wrap": "repeat"},
        ],
        donor_map={"tp_rcoil_hemp": "wood_plank"},
        size_units=42,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
