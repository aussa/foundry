from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# 90-degree bent cast-iron steam/water pipe elbow with heavy flanged bolted end collars
cz = 0.19
r_bend = 0.44
# Smooth 90-degree bend in XY plane from (-0.44, 0) curving to (0, +0.44)
bend_pts = [( -r_bend + math.sin(a) * r_bend, r_bend - math.cos(a) * r_bend, cz ) for a in [0.5 * math.pi * i / 10.0 for i in range(11)]]
add_tube(bm, uv_layer, bend_pts, 0.14, segs=16, samples=11, mat_idx=0)
# Flanged end collars at start (-0.44, 0, tangent along +X) and end (0, 0.44, tangent along +Y)
add_tube(bm, uv_layer, [(-r_bend - 0.04, 0.0, cz), (-r_bend + 0.04, 0.0, cz)], 0.19, segs=16, samples=2, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, r_bend - 0.04, cz), (0.0, r_bend + 0.04, cz)], 0.19, segs=16, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pipe_elbow",
        materials=[
            {"name": "tp_pelb_iron",   "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_pelb_flange", "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.48, "metallic": 0.88, "tint": [0.76, 0.78, 0.82]},
        ],
        donor_map={
            "tp_pelb_iron":   "iron_forged",
            "tp_pelb_flange": "iron_forged",
        },
        size_units=86,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
