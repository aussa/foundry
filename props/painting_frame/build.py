from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate gallery painting frame: crisp straight-white recessed canvas surrounded by a 2-tier stepped gilded frame
# Backing & crisp straight-white canvas
add_box(bm, uv_layer, (0.760, 0.020, 0.560), (0.0,  0.000, 0.280), mat_idx=0, bevel=0.002, uv_scale=2.0)
add_box(bm, uv_layer, (0.620, 0.012, 0.420), (0.0, -0.010, 0.280), mat_idx=1, uv_scale=1.0)

# Outer heavy carved wood/gold frame rails
add_box(bm, uv_layer, (0.820, 0.044, 0.058), ( 0.000, -0.016, 0.542), mat_idx=2, bevel=0.008, uv_scale=2.5)
add_box(bm, uv_layer, (0.820, 0.044, 0.058), ( 0.000, -0.016, 0.018), mat_idx=2, bevel=0.008, uv_scale=2.5)
add_box(bm, uv_layer, (0.058, 0.044, 0.580), (-0.381, -0.016, 0.280), mat_idx=2, bevel=0.008, uv_scale=2.5)
add_box(bm, uv_layer, (0.058, 0.044, 0.580), ( 0.381, -0.016, 0.280), mat_idx=2, bevel=0.008, uv_scale=2.5)

# Inner stepped gilded lip molding around the white canvas
add_box(bm, uv_layer, (0.700, 0.026, 0.026), ( 0.000, -0.018, 0.498), mat_idx=2, bevel=0.004, uv_scale=3.0)
add_box(bm, uv_layer, (0.700, 0.026, 0.026), ( 0.000, -0.018, 0.062), mat_idx=2, bevel=0.004, uv_scale=3.0)
add_box(bm, uv_layer, (0.026, 0.026, 0.460), (-0.324, -0.018, 0.280), mat_idx=2, bevel=0.004, uv_scale=3.0)
add_box(bm, uv_layer, (0.026, 0.026, 0.460), ( 0.324, -0.018, 0.280), mat_idx=2, bevel=0.004, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="painting_frame",
        materials=[
            {"name": "tp_paint_back",   "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.84},
            {"name": "tp_paint_canvas", "rgba": [0.97, 0.96, 0.94, 1.0], "roughness": 0.86, "tint": [1.0, 1.0, 1.0], "wrap": "clamp"},
            {"name": "tp_paint_frame",  "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.30, "metallic": 0.84},
        ],
        donor_map={
            "tp_paint_back":   "wood_dark",
            "tp_paint_canvas": "ceramic_cream",
            "tp_paint_frame":  "gold_ornate",
        },
        size_units=82,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
