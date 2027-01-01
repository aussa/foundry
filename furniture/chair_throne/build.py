from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate Hyrule Castle throne: stepped stone/wood base, tall gilded spire backrest, royal crimson velvet cushions & brass finials
add_box(bm, uv_layer, (0.840, 0.760, 0.100), (0.0, 0.00, 0.050), mat_idx=0, bevel=0.008, uv_scale=1.6)
for sx in (-0.34, 0.34):
    for sy in (-0.30, 0.30):
        add_box(bm, uv_layer, (0.075, 0.075, 0.440), (sx, sy, 0.320), mat_idx=0, bevel=0.006, uv_scale=2.0)
    # Tall rear pillars rising to gold finials (z = 1.62)
    add_box(bm, uv_layer, (0.075, 0.075, 1.120), (sx, 0.30, 1.060), mat_idx=0, bevel=0.006, uv_scale=2.0)
    add_sphere(bm, uv_layer, (sx, 0.30, 1.655), 0.050, segs=10, rings=5, mat_idx=2)
    # Heavy armrests with gold end knobs
    add_box(bm, uv_layer, (0.085, 0.640, 0.065), (sx, 0.00, 0.780), mat_idx=0, bevel=0.008, uv_scale=2.0)
    add_box(bm, uv_layer, (0.065, 0.065, 0.280), (sx, -0.28, 0.620), mat_idx=0, bevel=0.006, uv_scale=2.0)
    add_sphere(bm, uv_layer, (sx, -0.32, 0.780), 0.042, segs=10, rings=5, mat_idx=2)

# Seat base, tall carved backrest panel, gold crown pediment, and royal crimson velvet cushions
add_box(bm, uv_layer, (0.760, 0.680, 0.080), (0.0, 0.00, 0.500), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.640, 0.580, 0.095), (0.0, -0.02, 0.575), mat_idx=1, bevel=0.024, uv_scale=2.0)
add_box(bm, uv_layer, (0.680, 0.065, 1.040), (0.0,  0.30, 1.060), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.540, 0.085, 0.860), (0.0,  0.26, 1.040), mat_idx=1, bevel=0.020, uv_scale=2.0)
# Gilded royal crown crest at top
add_box(bm, uv_layer, (0.760, 0.090, 0.090), (0.0,  0.30, 1.600), mat_idx=2, bevel=0.010, uv_scale=2.5)
add_box(bm, uv_layer, (0.360, 0.085, 0.140), (0.0,  0.30, 1.700), mat_idx=2, bevel=0.012, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chair_throne",
        materials=[
            {"name": "tp_throne_wood",   "rgba": [0.34, 0.20, 0.10, 1.0], "roughness": 0.72},
            {"name": "tp_throne_velvet", "rgba": [0.64, 0.10, 0.14, 1.0], "roughness": 0.88, "tint": [0.72, 0.12, 0.16]},
            {"name": "tp_throne_gold",   "rgba": [0.82, 0.64, 0.20, 1.0], "roughness": 0.26, "metallic": 0.88},
        ],
        donor_map={
            "tp_throne_wood":   "wood_dark",
            "tp_throne_velvet": "ceramic_cream",
            "tp_throne_gold":   "gold_ornate",
        },
        size_units=178,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
