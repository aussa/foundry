from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Iron-banded wooden ore minecart overflowing with detailed multi-faceted ore rocks, gold-veined nuggets,
# and clustered hexagonal crystal formations (amber, Twilight cyan, and amethyst) jutting out naturally!
# 1. 4 flanged iron rail wheels + 2 axles + undercarriage
for sy in (-0.34, 0.34):
    add_tube(bm, uv_layer, [(-0.36, sy, 0.14), (0.36, sy, 0.14)], 0.022, segs=8, samples=2, mat_idx=1)
    for sx in (-0.31, 0.31):
        add_tube(bm, uv_layer, [(sx - 0.025, sy, 0.14), (sx + 0.025, sy, 0.14)], 0.135, segs=14, samples=2, mat_idx=1)
        fl_x = sx + (-0.028 if sx > 0 else 0.028)
        add_tube(bm, uv_layer, [(fl_x - 0.008, sy, 0.14), (fl_x + 0.008, sy, 0.14)], 0.155, segs=14, samples=2, mat_idx=1)
add_box(bm, uv_layer, (0.64, 1.04, 0.06), (0.0, 0.0, 0.25), mat_idx=1, uv_scale=2.0)
for sy in (-0.54, 0.54):
    add_box(bm, uv_layer, (0.44, 0.06, 0.08), (0.0, sy, 0.26), mat_idx=1, uv_scale=3.0)

# 2. Hollow wooden hopper tub + iron corner straps & rim
add_box(bm, uv_layer, (0.70, 1.00, 0.04), (0.0, 0.0, 0.30), mat_idx=0, uv_scale=2.0)
for sx in (-0.35, 0.35):
    add_box(bm, uv_layer, (0.045, 1.04, 0.52), (sx, 0.0, 0.56), mat_idx=0, uv_scale=2.0)
for sy in (-0.50, 0.50):
    add_box(bm, uv_layer, (0.74, 0.045, 0.52), (0.0, sy, 0.56), mat_idx=0, uv_scale=2.0)
for sx in (-0.37, 0.37):
    for sy in (-0.52, 0.52):
        add_box(bm, uv_layer, (0.055, 0.055, 0.54), (sx, sy, 0.56), mat_idx=1, uv_scale=3.0)
for sx in (-0.36, 0.36):
    add_box(bm, uv_layer, (0.060, 1.06, 0.040), (sx, 0.0, 0.82), mat_idx=1, uv_scale=3.0)
for sy in (-0.51, 0.51):
    add_box(bm, uv_layer, (0.76, 0.060, 0.040), (0.0, sy, 0.82), mat_idx=1, uv_scale=3.0)

# 3. Mounded dark ore bed + 16 varied faceted ore chunks & gleaming gold-ore nuggets
add_box(bm, uv_layer, (0.64, 0.94, 0.42), (0.0, 0.0, 0.53), mat_idx=2, uv_scale=2.0)
rocks = [
    (-0.16, -0.28, 0.78, 0.13, (1.1, 0.9, 0.7), 2), ( 0.16, -0.22, 0.78, 0.12, (0.9, 1.2, 0.75), 2),
    ( 0.00,  0.00, 0.85, 0.16, (1.15, 1.0, 0.8), 2), (-0.18,  0.22, 0.79, 0.13, (1.0, 1.1, 0.7), 2),
    ( 0.16,  0.26, 0.77, 0.13, (1.2, 0.9, 0.7), 2), (-0.02, -0.36, 0.76, 0.11, (1.1, 0.85, 0.7), 2),
    ( 0.04,  0.36, 0.76, 0.12, (0.95, 1.1, 0.7), 2), (-0.21, -0.02, 0.78, 0.12, (0.9, 1.1, 0.75), 2),
    ( 0.21,  0.04, 0.78, 0.11, (1.0, 0.9, 0.8), 2), (-0.08, -0.14, 0.84, 0.11, (1.0, 1.0, 0.8), 5),
    ( 0.10,  0.12, 0.83, 0.10, (1.1, 0.85, 0.75), 5), (-0.10,  0.14, 0.82, 0.09, (0.9, 1.1, 0.7), 2),
    ( 0.12, -0.08, 0.82, 0.09, (1.0, 0.9, 0.7), 2), ( 0.00, -0.22, 0.81, 0.10, (1.1, 0.9, 0.7), 5),
]
for rx, ry, rz, rr, rsc, rmat in rocks:
    add_sphere(bm, uv_layer, (rx, ry, rz), rr, segs=6, rings=4, scale=rsc, mat_idx=rmat)

# 4. 4 multi-shard hexagonal crystal clusters (each with a tall main prism + 2 angled daughter crystals!)
def add_crystal_prism(p0, p1, r_base, mat_idx):
    # Hexagonal prism shaft + sharp faceted pyramid tip
    v0, v1 = Vector(p0), Vector(p1)
    vm = v0.lerp(v1, 0.76)
    add_tube(bm, uv_layer, [v0, vm, v1], [r_base, r_base * 0.92, 0.003], segs=6, samples=3, mat_idx=mat_idx)

clusters = [
    # Amber crystal cluster (front-left)
    ((-0.10, -0.16, 0.78), [((-0.08, -0.06, 0.28), 0.036), ((-0.16, -0.10, 0.19), 0.024), (( 0.02, -0.14, 0.17), 0.022)], 3),
    # Twilight cyan crystal cluster (center-right)
    (( 0.08,  0.06, 0.80), [(( 0.10,  0.08, 0.30), 0.038), (( 0.18, -0.02, 0.20), 0.024), (( 0.02,  0.16, 0.18), 0.022)], 4),
    # Amethyst crystal cluster (rear-left)
    ((-0.06,  0.24, 0.76), [((-0.08,  0.12, 0.24), 0.032), ((-0.16,  0.06, 0.16), 0.022)], 6),
    # Small amber cluster (front-right)
    (( 0.14, -0.24, 0.75), [(( 0.08, -0.10, 0.20), 0.028), (( 0.14,  0.02, 0.14), 0.020)], 3),
]
for base_pt, shards, cmat in clusters:
    bx, by, bz = base_pt
    for (dx, dy, dz), rb in shards:
        add_crystal_prism((bx, by, bz), (bx + dx, by + dy, bz + dz), rb, cmat)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="minecart_full",
        materials=[
            {"name": "tp_mcf_wood",  "rgba": [0.36, 0.23, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_mcf_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
            {"name": "tp_mcf_ore",   "rgba": [0.28, 0.29, 0.31, 1.0], "roughness": 0.88, "tint": [0.60, 0.62, 0.66]},
            {"name": "tp_mcf_amber", "rgba": [0.94, 0.62, 0.14, 1.0], "roughness": 0.18, "tint": [0.98, 0.68, 0.18]},
            {"name": "tp_mcf_cyan",  "rgba": [0.18, 0.86, 0.84, 1.0], "roughness": 0.18, "tint": [0.22, 0.94, 0.92]},
            {"name": "tp_mcf_gold",  "rgba": [0.84, 0.66, 0.20, 1.0], "roughness": 0.30, "metallic": 0.88},
            {"name": "tp_mcf_ameth", "rgba": [0.62, 0.24, 0.82, 1.0], "roughness": 0.18, "tint": [0.72, 0.30, 0.92]},
        ],
        donor_map={
            "tp_mcf_wood":  "wood_dark",
            "tp_mcf_iron":  "iron_forged",
            "tp_mcf_ore":   "stone_dark",
            "tp_mcf_amber": "ceramic_cream",
            "tp_mcf_cyan":  "ceramic_cream",
            "tp_mcf_gold":  "gold_ornate",
            "tp_mcf_ameth": "ceramic_cream",
        },
        size_units=118,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
