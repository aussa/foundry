from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Full-length standing cheval floor mirror: twin upright wooden stand posts on arched feet + framed tilting mirror
for sx in (-0.34, 0.34):
    add_box(bm, uv_layer, (0.048, 0.420, 0.045), (sx, 0.0, 0.022), mat_idx=0, bevel=0.006, uv_scale=2.0)
    add_box(bm, uv_layer, (0.044, 0.044, 1.320), (sx, 0.0, 0.680), mat_idx=0, bevel=0.005, uv_scale=2.0)
    add_sphere(bm, uv_layer, (sx, 0.0, 1.360), 0.030, segs=8, rings=4, mat_idx=2)
add_box(bm, uv_layer, (0.680, 0.040, 0.042), (0.0, 0.0, 0.160), mat_idx=0, bevel=0.004, uv_scale=2.0)

# Framed tall mirror body mounted between the upright posts with twin brass pivot pins (zero floating!)
add_box(bm, uv_layer, (0.580, 0.038, 1.440), (0.0, 0.0, 0.960), mat_idx=0, bevel=0.006, uv_scale=1.6)
add_box(bm, uv_layer, (0.480, 0.016, 1.340), (0.0, -0.016, 0.960), mat_idx=1, uv_scale=1.6)
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.285, 0.0, 0.960), (sx * 0.368, 0.0, 0.960)], 0.014, segs=8, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mirror_standing",
        materials=[
            {"name": "tp_mstand_wood",  "rgba": [0.42, 0.24, 0.12, 1.0], "roughness": 0.78},
            {"name": "tp_mstand_glass", "rgba": [0.88, 0.92, 0.95, 1.0], "roughness": 0.02, "metallic": 1.00, "tint": [0.92, 0.95, 0.98]},
            {"name": "tp_mstand_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_mstand_wood":  "wood_dark",
            "tp_mstand_glass": "ceramic_cream",
            "tp_mstand_brass": "gold_ornate",
        },
        size_units=168,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
