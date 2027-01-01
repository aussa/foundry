from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Closed wooden cupboard with overhanging top, twin paneled doors, brass knobs, and short corner feet
for sx in (-0.42, 0.42):
    for sy in (-0.20, 0.20):
        add_box(bm, uv_layer, (0.065, 0.065, 0.080), (sx, sy, 0.040), mat_idx=0, bevel=0.004, uv_scale=2.0)
add_box(bm, uv_layer, (0.940, 0.480, 0.820), (0.0, 0.0, 0.490), mat_idx=0, bevel=0.006, uv_scale=1.6)
add_box(bm, uv_layer, (1.020, 0.540, 0.045), (0.0, 0.0, 0.922), mat_idx=1, bevel=0.007, uv_scale=1.6)
# Twin paneled doors & brass knobs on -Y
for dx in (-0.225, 0.225):
    add_box(bm, uv_layer, (0.420, 0.024, 0.720), (dx, -0.246, 0.490), mat_idx=1, bevel=0.005, uv_scale=2.0)
    add_sphere(bm, uv_layer, (dx * 0.22, -0.268, 0.520), 0.018, segs=8, rings=4, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cabinet",
        materials=[
            {"name": "tp_cab_body",  "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_cab_door",  "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.76},
            {"name": "tp_cab_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_cab_body":  "wood_dark",
            "tp_cab_door":  "wood_plank",
            "tp_cab_brass": "gold_ornate",
        },
        size_units=102,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
