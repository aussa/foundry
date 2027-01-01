from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Standing spoked wooden wagon wheel (0.96m diameter): heavy wooden felloe rim, forged iron outer tire band,
# 10 turned wooden spokes, and iron-banded central wooden hub
cz = 0.48
# 1. Wooden rim (r = 0.44) & outer iron tire band (r = 0.47) in XZ plane
rim_pts = [(math.cos(2 * math.pi * i / 24) * 0.44, 0.0, cz + math.sin(2 * math.pi * i / 24) * 0.44) for i in range(25)]
add_tube(bm, uv_layer, rim_pts, (0.036, 0.032), segs=8, samples=24, mat_idx=0, cap_start=False, cap_end=False)
tire_pts = [(math.cos(2 * math.pi * i / 24) * 0.475, 0.0, cz + math.sin(2 * math.pi * i / 24) * 0.475) for i in range(25)]
add_tube(bm, uv_layer, tire_pts, (0.010, 0.035), segs=6, samples=24, mat_idx=1, cap_start=False, cap_end=False)

# 2. Central wooden hub with iron collar bands
add_tube(bm, uv_layer, [(0.0, -0.095, cz), (0.0, 0.095, cz)], 0.088, segs=14, samples=2, mat_idx=0)
for sy in (-0.080, 0.080):
    add_tube(bm, uv_layer, [(0.0, sy - 0.012, cz), (0.0, sy + 0.012, cz)], 0.094, segs=14, samples=2, mat_idx=1)

# 3. 10 radial wooden spokes
for i in range(10):
    a = 2.0 * math.pi * i / 10.0
    add_tube(bm, uv_layer, [(0.0, 0.0, cz), (math.cos(a) * 0.43, 0.0, cz + math.sin(a) * 0.43)], [0.022, 0.016], segs=6, samples=2, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wagon_wheel",
        materials=[
            {"name": "tp_wwhl_wood", "rgba": [0.40, 0.25, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_wwhl_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_wwhl_wood": "wood_dark",
            "tp_wwhl_iron": "iron_forged",
        },
        size_units=96,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
