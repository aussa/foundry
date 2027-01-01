from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden-handle wire kitchen whisk lying along X with 4 balloon wire loops
add_tube(bm, uv_layer, [(-0.140, 0.0, 0.026), (-0.080, 0.0, 0.026), (-0.020, 0.0, 0.026)], [0.011, 0.014, 0.010], segs=10, samples=6, mat_idx=0)
# Metal ferrule collar
add_tube(bm, uv_layer, [(-0.024, 0.0, 0.026), (-0.004, 0.0, 0.026)], 0.011, segs=10, samples=2, mat_idx=1)

# 4 crisscrossing balloon wire loops extending +X
for i in range(4):
    a = math.radians(i * 45)
    dy, dz = math.cos(a), math.sin(a)
    pts = [
        (-0.006, 0.0, 0.026),
        ( 0.045, dy * 0.026, 0.026 + dz * 0.026),
        ( 0.110, dy * 0.028, 0.026 + dz * 0.028),
        ( 0.142, 0.0, 0.026),
        ( 0.110, -dy * 0.028, 0.026 - dz * 0.028),
        ( 0.045, -dy * 0.026, 0.026 - dz * 0.026),
        (-0.006, 0.0, 0.026),
    ]
    add_tube(bm, uv_layer, pts, 0.0022, segs=5, samples=14, mat_idx=1, cap_start=False, cap_end=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="whisk",
        materials=[
            {"name": "tp_whisk_wood", "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.78},
            {"name": "tp_whisk_wire", "rgba": [0.46, 0.48, 0.50, 1.0], "roughness": 0.32, "metallic": 0.88},
        ],
        donor_map={
            "tp_whisk_wood": "wood_dark",
            "tp_whisk_wire": "iron_forged",
        },
        size_units=28,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
