from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall tavern counter bar stool: round beveled wooden seat, 4 splayed legs, and circular iron footrest ring
add_lathe(bm, uv_layer, [(0.165, 0.710), (0.178, 0.720), (0.178, 0.748), (0.165, 0.758)], segs=18, mat_fn=0, u_fn=2.0)

for i in range(4):
    a = math.radians(i * 90 + 45)
    add_tube(bm, uv_layer, [(0.215 * math.cos(a), 0.215 * math.sin(a), 0.000), (0.115 * math.cos(a), 0.115 * math.sin(a), 0.718)], [0.017, 0.022], segs=8, samples=4, mat_idx=1)

# Circular iron footrest ring around the legs at z = 0.24
r_pts = [(0.180 * math.cos(2 * math.pi * k / 18), 0.180 * math.sin(2 * math.pi * k / 18), 0.240) for k in range(19)]
add_tube(bm, uv_layer, r_pts, 0.009, segs=6, samples=19, mat_idx=2, cap_start=False, cap_end=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="bar_stool",
        materials=[
            {"name": "tp_bstool_seat", "rgba": [0.56, 0.38, 0.20, 1.0], "roughness": 0.76},
            {"name": "tp_bstool_legs", "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.82},
            {"name": "tp_bstool_iron", "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.42, "metallic": 0.84},
        ],
        donor_map={
            "tp_bstool_seat": "wood_plank",
            "tp_bstool_legs": "wood_dark",
            "tp_bstool_iron": "iron_forged",
        },
        size_units=76,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
