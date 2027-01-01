from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall double-door wooden armoire/wardrobe: heavy crown cornice, twin tall paneled doors, brass handles & base plinth
add_box(bm, uv_layer, (1.160, 0.600, 1.920), (0.0, 0.0, 1.020), mat_idx=0, bevel=0.008, uv_scale=1.2)
add_box(bm, uv_layer, (1.260, 0.680, 0.085), (0.0, -0.01, 2.022), mat_idx=0, bevel=0.010, uv_scale=1.4)
add_box(bm, uv_layer, (1.200, 0.630, 0.090), (0.0, -0.01, 0.045), mat_idx=0, bevel=0.006, uv_scale=1.4)
# Twin tall double doors + brass handles on -Y
for dx in (-0.275, 0.275):
    add_box(bm, uv_layer, (0.520, 0.028, 1.760), (dx, -0.308, 1.020), mat_idx=1, bevel=0.006, uv_scale=1.5)
    add_box(bm, uv_layer, (0.022, 0.028, 0.110), (dx * 0.18, -0.332, 1.040), mat_idx=2, bevel=0.004, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wardrobe",
        materials=[
            {"name": "tp_ward_body",  "rgba": [0.40, 0.24, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_ward_door",  "rgba": [0.52, 0.34, 0.18, 1.0], "roughness": 0.76},
            {"name": "tp_ward_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_ward_body":  "wood_dark",
            "tp_ward_door":  "wood_plank",
            "tp_ward_brass": "gold_ornate",
        },
        size_units=206,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
