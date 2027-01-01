from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Engraved Twilight-style stone rune tablet standing upright on a chiseled base, with recessed border and glowing cyan-teal carved rune inlays
# Chiseled stepped stone base
add_box(bm, uv_layer, (0.280, 0.100, 0.036), (0.0, 0.0, 0.018), mat_idx=0, uv_scale=2.5)
# Main upright stone tablet slab
add_box(bm, uv_layer, (0.240, 0.056, 0.320), (0.0, 0.0, 0.196), mat_idx=0, uv_scale=2.5)
# Tapered arched stone crown at top
add_box(bm, uv_layer, (0.200, 0.054, 0.044), (0.0, 0.0, 0.376), mat_idx=0, uv_scale=2.5)
add_box(bm, uv_layer, (0.140, 0.052, 0.032), (0.0, 0.0, 0.412), mat_idx=0, uv_scale=2.5)

# Raised stone border frame on front (+Y) and back (-Y)
for sy in (-0.029, 0.029):
    add_box(bm, uv_layer, (0.210, 0.008, 0.016), (0.0, sy, 0.340), mat_idx=1, uv_scale=3.0)
    add_box(bm, uv_layer, (0.210, 0.008, 0.016), (0.0, sy, 0.062), mat_idx=1, uv_scale=3.0)
    add_box(bm, uv_layer, (0.016, 0.008, 0.294), (-0.097, sy, 0.201), mat_idx=1, uv_scale=3.0)
    add_box(bm, uv_layer, (0.016, 0.008, 0.294), ( 0.097, sy, 0.201), mat_idx=1, uv_scale=3.0)

# Glowing Twilight cyan-teal rune glyphs inlaid on the front face (+Y = 0.030)
ry = 0.030
# Central vertical spine + diamond eye symbol at top
add_box(bm, uv_layer, (0.012, 0.005, 0.190), (0.0, ry, 0.195), mat_idx=2, uv_scale=4.0)
# Top diamond
add_tube(bm, uv_layer, [(0.0, ry, 0.315), (0.042, ry, 0.280), (0.0, ry, 0.245), (-0.042, ry, 0.280), (0.0, ry, 0.315)], 0.005, segs=5, samples=5, mat_idx=2)
# Horizontal rune crossbars & angular branches
for rz, w in ((0.220, 0.130), (0.170, 0.100), (0.120, 0.130)):
    add_box(bm, uv_layer, (w, 0.005, 0.010), (0.0, ry, rz), mat_idx=2, uv_scale=4.0)
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.062, ry, 0.220), (sx * 0.062, ry, 0.185)], 0.005, segs=5, samples=2, mat_idx=2)
    add_tube(bm, uv_layer, [(sx * 0.062, ry, 0.120), (sx * 0.062, ry, 0.150)], 0.005, segs=5, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="rune_tablet",
        materials=[
            {"name": "tp_rune_stone", "rgba": [0.36, 0.36, 0.38, 1.0], "roughness": 0.88},
            {"name": "tp_rune_trim",  "rgba": [0.28, 0.29, 0.31, 1.0], "roughness": 0.85, "tint": [0.72, 0.74, 0.78]},
            {"name": "tp_rune_glow",  "rgba": [0.22, 0.88, 0.82, 1.0], "roughness": 0.20, "tint": [0.25, 0.96, 0.90]},
        ],
        donor_map={
            "tp_rune_stone": "stone_dark",
            "tp_rune_trim":  "stone_dark",
            "tp_rune_glow":  "ceramic_cream",
        },
        size_units=43,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
