from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved castle/bridge stone balustrade parapet (2.0w x 1.04h): stepped stone plinth, 2 heavy end piers,
# 5 sculpted classical stone balusters, and a wide beveled coping handrail
# 1. Stepped stone base plinth (z=0..0.20)
add_box(bm, uv_layer, (2.00, 0.32, 0.20), (0.0, 0.0, 0.10), mat_idx=1, bevel=0.014, uv_scale=1.2)
# 2. Heavy square end piers at x = ±0.88 (z=0.20..1.04)
for sx in (-0.88, 0.88):
    add_box(bm, uv_layer, (0.24, 0.30, 0.84), (sx, 0.0, 0.62), mat_idx=0, bevel=0.012, uv_scale=1.4)
    add_box(bm, uv_layer, (0.28, 0.34, 0.08), (sx, 0.0, 1.06), mat_idx=1, bevel=0.012, uv_scale=1.4)

# 3. 5 classical sculpted stone balusters between the piers
bal_prof = [
    (0.068, 0.20), (0.068, 0.26), (0.044, 0.34), (0.072, 0.50),
    (0.042, 0.70), (0.062, 0.82), (0.068, 0.88),
]
for i in range(5):
    bx = -0.52 + i * 0.26
    add_lathe(bm, uv_layer, bal_prof, segs=10, mat_idx=0, center=(bx, 0.0, 0.0))

# 4. Wide beveled stone coping handrail (z=0.88..1.02)
add_box(bm, uv_layer, (1.80, 0.34, 0.14), (0.0, 0.0, 0.95), mat_idx=1, bevel=0.016, uv_scale=1.2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="railing_stone",
        materials=[
            {"name": "tp_rstn_stone", "rgba": [0.44, 0.43, 0.41, 1.0], "roughness": 0.88},
            {"name": "tp_rstn_trim",  "rgba": [0.35, 0.35, 0.34, 1.0], "roughness": 0.86, "tint": [0.80, 0.80, 0.78]},
        ],
        donor_map={
            "tp_rstn_stone": "stone_dark",
            "tp_rstn_trim":  "stone_dark",
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
