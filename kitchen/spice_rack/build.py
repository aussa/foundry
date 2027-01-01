from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall-mounted wooden spice shelf with guard rail and 4 randomized translucent glass spice jars:
# 2 herb jars (dark rosemary & bright oregano) + 2 powder jars (red paprika & golden turmeric) at varied fullness!
import random
rng = random.Random(19)

# Backboard, shelf plank, two side brackets, and front guard rail
add_box(bm, uv_layer, (0.440, 0.018, 0.160), (0.0, -0.055, 0.080), mat_idx=0, bevel=0.002, uv_scale=2.5)
add_box(bm, uv_layer, (0.440, 0.110, 0.018), (0.0,  0.000, 0.009), mat_idx=0, bevel=0.002, uv_scale=2.5)
for sx in (-0.211, 0.211):
    add_box(bm, uv_layer, (0.018, 0.110, 0.120), (sx, 0.000, 0.060), mat_idx=0, bevel=0.002, uv_scale=2.5)
add_box(bm, uv_layer, (0.424, 0.012, 0.016), (0.0, 0.048, 0.048), mat_idx=0, bevel=0.002, uv_scale=2.5)

# 4 translucent glass jars resting on shelf (z = 0.018) with slightly randomized positions & varied contents/fullness
# (base_x, fill_height, content_mat_idx, is_herb)
jar_specs = [
    (-0.145, 0.048, 3, True),   # Dark rosemary herbs (medium-high)
    (-0.048, 0.034, 4, False),  # Red paprika powder (half full)
    ( 0.048, 0.058, 5, True),   # Bright basil/oregano herbs (almost full)
    ( 0.145, 0.026, 6, False),  # Golden turmeric powder (low)
]
for bx, fill_h, c_mat, is_herb in jar_specs:
    jx = bx + rng.uniform(-0.010, 0.010)
    jy = rng.uniform(-0.008, 0.008)
    # Translucent glass jar + cork
    prof = [(0.024, 0.018, 1), (0.026, 0.082, 1), (0.016, 0.094, 1), (0.016, 0.108, 2)]
    rings = [
        [bm.verts.new((jx + r * math.cos(2 * math.pi * k / 12), jy + r * math.sin(2 * math.pi * k / 12), z)) for k in range(12)]
        for r, z, _ in prof
    ]
    connect_rings(bm, uv_layer, rings, mat_fn=lambda i: prof[i][2])
    cap_ring(bm, uv_layer, rings[0], 1, flip=True)
    cap_ring(bm, uv_layer, rings[-1], 2)

    # Inner spice/herb fill resting on jar bottom (z = 0.021)
    c_prof = [(0.021, 0.021), (0.022, 0.021 + fill_h), (0.018 if not is_herb else 0.015, 0.021 + fill_h + (0.006 if is_herb else 0.002))]
    c_rings = [
        [bm.verts.new((jx + r * (1.0 + (0.08 * math.sin(5 * k) if is_herb else 0.0)) * math.cos(2 * math.pi * k / 10),
                       jy + r * (1.0 + (0.08 * math.sin(5 * k) if is_herb else 0.0)) * math.sin(2 * math.pi * k / 10), z))
         for k in range(10)]
        for r, z in c_prof
    ]
    connect_rings(bm, uv_layer, c_rings, c_mat)
    cap_ring(bm, uv_layer, c_rings[0], c_mat, flip=True)
    cap_ring(bm, uv_layer, c_rings[-1], c_mat)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="spice_rack",
        materials=[
            {"name": "tp_srack_wood",     "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_srack_glass",    "rgba": [0.85, 0.90, 0.92, 1.0], "roughness": 0.08, "alpha": 0.32, "ior": 1.50},
            {"name": "tp_srack_cork",     "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.88},
            {"name": "tp_srack_herb1",    "rgba": [0.18, 0.38, 0.16, 1.0], "roughness": 0.86, "tint": [0.22, 0.44, 0.18]},
            {"name": "tp_srack_paprika",  "rgba": [0.78, 0.20, 0.12, 1.0], "roughness": 0.90, "tint": [0.86, 0.22, 0.12]},
            {"name": "tp_srack_herb2",    "rgba": [0.34, 0.56, 0.22, 1.0], "roughness": 0.86, "tint": [0.42, 0.68, 0.26]},
            {"name": "tp_srack_turmeric", "rgba": [0.92, 0.68, 0.14, 1.0], "roughness": 0.90, "tint": [0.98, 0.74, 0.16]},
        ],
        donor_map={
            "tp_srack_wood":     "wood_dark",
            "tp_srack_glass":    "glass_smooth",
            "tp_srack_cork":     "wood_plank",
            "tp_srack_herb1":    "moss_green",
            "tp_srack_paprika":  "ceramic_cream",
            "tp_srack_herb2":    "moss_green",
            "tp_srack_turmeric": "ceramic_cream",
        },
        size_units=44,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
