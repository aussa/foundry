from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved stone temple altar: stepped stone plinth, recessed fluted body, gilded trim band, and heavy beveled altar slab
add_box(bm, uv_layer, (1.840, 0.960, 0.120), (0.0, 0.0, 0.060), mat_idx=0, bevel=0.010, uv_scale=1.2)
add_box(bm, uv_layer, (1.640, 0.780, 0.100), (0.0, 0.0, 0.170), mat_idx=0, bevel=0.008, uv_scale=1.2)
add_box(bm, uv_layer, (1.460, 0.640, 0.680), (0.0, 0.0, 0.560), mat_idx=0, bevel=0.010, uv_scale=1.2)
# Gold ornate frieze band + heavy overhanging altar top slab
add_box(bm, uv_layer, (1.520, 0.680, 0.075), (0.0, 0.0, 0.890), mat_idx=1, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (1.760, 0.880, 0.110), (0.0, 0.0, 0.985), mat_idx=0, bevel=0.012, uv_scale=1.2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="altar",
        materials=[
            {"name": "tp_altar_stone", "rgba": [0.50, 0.48, 0.45, 1.0], "roughness": 0.84},
            {"name": "tp_altar_gold",  "rgba": [0.76, 0.58, 0.22, 1.0], "roughness": 0.34, "metallic": 0.78},
        ],
        donor_map={
            "tp_altar_stone": "stone_dark",
            "tp_altar_gold":  "gold_band",
        },
        size_units=184,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
