from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rectangular wooden serving tray with raised gallery rim and twin brass side handles
# Flat tray floor
add_box(bm, uv_layer, (0.420, 0.280, 0.014), (0.0, 0.0, 0.007), mat_idx=0, bevel=0.002, uv_scale=2.5)
# 4 raised rim rails
for sy in (-0.132, 0.132):
    add_box(bm, uv_layer, (0.420, 0.016, 0.028), (0.0, sy, 0.022), mat_idx=0, bevel=0.002, uv_scale=2.5)
for sx in (-0.202, 0.202):
    add_box(bm, uv_layer, (0.016, 0.280, 0.028), (sx, 0.0, 0.022), mat_idx=0, bevel=0.002, uv_scale=2.5)
    # Brass arch handle on each end
    add_tube(bm, uv_layer, [(sx, -0.055, 0.036), (sx * 1.05, -0.048, 0.062), (sx * 1.05, 0.048, 0.062), (sx, 0.055, 0.036)], 0.0055, segs=6, samples=8, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="tray_serving",
        materials=[
            {"name": "tp_tray_wood",  "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.72},
            {"name": "tp_tray_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.85},
        ],
        donor_map={
            "tp_tray_wood":  "wood_dark",
            "tp_tray_brass": "gold_ornate",
        },
        size_units=44,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
