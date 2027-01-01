from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Damaged/breached version of wall_stone: uses the exact same stepped plinth, multi-toned ashlar courses,
# mid stringcourse & cornice cap, with a jagged crumbled breach blown through the center and fallen matching rubble blocks at the base!
# 1. Stepped dark stone base plinth (intact on sides, chipped lower in center breach)
add_box(bm, uv_layer, (0.68, 0.46, 0.22), (-0.66, 0.0, 0.11), mat_idx=3, bevel=0.015, uv_scale=1.4)
add_box(bm, uv_layer, (0.64, 0.42, 0.16), (-0.68, 0.0, 0.30), mat_idx=3, bevel=0.014, uv_scale=1.4)
add_box(bm, uv_layer, (0.68, 0.46, 0.22), ( 0.66, 0.0, 0.11), mat_idx=3, bevel=0.015, uv_scale=1.4)
add_box(bm, uv_layer, (0.64, 0.42, 0.16), ( 0.68, 0.0, 0.30), mat_idx=3, bevel=0.014, uv_scale=1.4)
add_box(bm, uv_layer, (0.68, 0.40, 0.18), ( 0.00, 0.0, 0.09), mat_idx=3, bevel=0.014, uv_scale=1.4)

# 2. Same 6 staggered courses of multi-toned ashlar blocks as wall_stone, with center blocks removed to form a jagged breach!
courses = [
    (0.55, 0.30, [(-0.74, 0.48, 0), (-0.34, 0.28, 1), (0.36, 0.28, 2), (0.78, 0.40, 0)]),
    (0.87, 0.30, [(-0.82, 0.34, 2), (-0.48, 0.30, 0), (0.68, 0.56, 2)]),
    (1.19, 0.28, [(-0.72, 0.52, 1), (0.72, 0.50, 0)]),
    # Mid stringcourse fragments at z = 1.38
    (1.58, 0.30, [(-0.78, 0.40, 0), (0.76, 0.44, 0)]),
    (1.90, 0.30, [(-0.74, 0.48, 2), (0.82, 0.34, 2)]),
    (2.22, 0.28, [(-0.78, 0.40, 1)]),
]
for rz, rh, blocks in courses:
    for bx, bw, bmat in blocks:
        depth = 0.385 + (0.012 if bmat == 1 else 0.0)
        add_box(bm, uv_layer, (bw - 0.008, depth, rh + 0.016), (bx, 0.0, rz), mat_idx=bmat, bevel=0.012, uv_scale=1.3)

# Broken mid-stringcourse & top cornice remnants on the intact left & right piers
add_box(bm, uv_layer, (0.54, 0.44, 0.08), (-0.73, 0.0, 1.38), mat_idx=3, bevel=0.010, uv_scale=1.5)
add_box(bm, uv_layer, (0.50, 0.44, 0.08), ( 0.75, 0.0, 1.38), mat_idx=3, bevel=0.010, uv_scale=1.5)
add_box(bm, uv_layer, (0.44, 0.48, 0.14), (-0.78, 0.0, 2.44), mat_idx=1, bevel=0.016, uv_scale=1.3)

# 3. Fallen matching multi-toned rubble blocks resting on the ground around the breach
rubble = [
    (-0.16, -0.26, 0.12, (0.34, 0.28, 0.24), 1),
    ( 0.22, -0.30, 0.10, (0.32, 0.24, 0.20), 0),
    ( 0.02, -0.46, 0.08, (0.26, 0.22, 0.16), 2),
    (-0.08,  0.28, 0.11, (0.34, 0.26, 0.22), 0),
    ( 0.26,  0.24, 0.09, (0.28, 0.22, 0.18), 3),
    (-0.34, -0.34, 0.07, (0.22, 0.18, 0.14), 2),
]
for rx, ry, rz, rsz, rmat in rubble:
    add_box(bm, uv_layer, rsz, (rx, ry, rz), mat_idx=rmat, bevel=0.016, uv_scale=1.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wall_damaged",
        materials=[
            {"name": "tp_wdam_base",  "rgba": [0.46, 0.45, 0.43, 1.0], "roughness": 0.90, "tint": [0.92, 0.90, 0.86]},
            {"name": "tp_wdam_warm",  "rgba": [0.48, 0.44, 0.39, 1.0], "roughness": 0.88, "tint": [0.84, 0.78, 0.70]},
            {"name": "tp_wdam_cool",  "rgba": [0.38, 0.40, 0.42, 1.0], "roughness": 0.90, "tint": [0.74, 0.78, 0.82]},
            {"name": "tp_wdam_slate", "rgba": [0.30, 0.31, 0.32, 1.0], "roughness": 0.88, "tint": [0.64, 0.65, 0.68]},
        ],
        donor_map={
            "tp_wdam_base":  "stone_dark",
            "tp_wdam_warm":  "stone_dark",
            "tp_wdam_cool":  "stone_dark",
            "tp_wdam_slate": "stone_dark",
        },
        size_units=250,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
