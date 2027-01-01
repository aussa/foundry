from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy carpenter's timber workbench with thick plank tabletop, sturdy legs, lower storage shelf, tool well, and front wood/iron screw vise
# 1. 4 heavy timber legs (z=0..0.82)
for sx in (-0.68, 0.68):
    for sy in (-0.28, 0.28):
        add_box(bm, uv_layer, (0.088, 0.088, 0.82), (sx, sy, 0.41), mat_idx=0, uv_scale=2.0)
# Lower stretcher rails & storage shelf (z=0.20)
for sy in (-0.28, 0.28):
    add_box(bm, uv_layer, (1.42, 0.064, 0.064), (0.0, sy, 0.20), mat_idx=0, uv_scale=2.0)
add_box(bm, uv_layer, (1.36, 0.54, 0.032), (0.0, 0.0, 0.22), mat_idx=1, uv_scale=2.0)

# 2. Thick butcher-block plank tabletop (z=0.82..0.90) + raised rear tool-well lip
add_box(bm, uv_layer, (1.64, 0.72, 0.076), (0.0, 0.0, 0.858), mat_idx=1, bevel=0.005, uv_scale=2.0)
add_box(bm, uv_layer, (1.64, 0.036, 0.060), (0.0, 0.342, 0.916), mat_idx=0, uv_scale=2.0)

# 3. Front carpenter's wood/iron screw vise mounted on the front-left (-X, -Y)
vx = -0.44
# Wooden vise jaw block slightly open from front edge (y = -0.42)
add_box(bm, uv_layer, (0.34, 0.056, 0.120), (vx, -0.42, 0.83), mat_idx=0, bevel=0.004, uv_scale=3.0)
# Twin iron guide rods & central screw spindle connecting jaw to bench
add_tube(bm, uv_layer, [(vx, -0.35, 0.83), (vx, -0.50, 0.83)], 0.016, segs=8, samples=2, mat_idx=2)
for dx in (-0.11, 0.11):
    add_tube(bm, uv_layer, [(vx + dx, -0.35, 0.83), (vx + dx, -0.43, 0.83)], 0.010, segs=6, samples=2, mat_idx=2)
# Crossed wooden vise tommy-bar handle through the screw hub
add_tube(bm, uv_layer, [(vx - 0.14, -0.485, 0.83), (vx + 0.14, -0.485, 0.83)], 0.012, segs=8, samples=2, mat_idx=1)
for sx in (-0.145, 0.145):
    add_sphere(bm, uv_layer, (vx + sx, -0.485, 0.83), 0.017, segs=8, rings=5, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="workbench",
        materials=[
            {"name": "tp_wb_dark", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.78},
            {"name": "tp_wb_top",  "rgba": [0.52, 0.35, 0.19, 1.0], "roughness": 0.74},
            {"name": "tp_wb_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_wb_dark": "wood_dark",
            "tp_wb_top":  "wood_plank",
            "tp_wb_iron": "iron_forged",
        },
        size_units=165,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
