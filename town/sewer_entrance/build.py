from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Arched stone sewer/culvert entrance (2.20w x 1.75h): heavy stone headwall & wing piers,
# projecting keystone stone arch, recessed open culvert opening, and heavy vertical forged-iron sewer grate bars
# 1. Left & right stone headwall piers (z = 0..1.65) + top stone coping cap
for sx in (-0.82, 0.82):
    add_box(bm, uv_layer, (0.56, 0.44, 1.65), (sx, 0.0, 0.825), mat_idx=0, bevel=0.016, uv_scale=1.2)
add_box(bm, uv_layer, (2.24, 0.50, 0.14), (0.0, 0.0, 1.72), mat_idx=0, bevel=0.016, uv_scale=1.2)
# Stone sill floor across the culvert mouth
add_box(bm, uv_layer, (1.16, 0.46, 0.10), (0.0, 0.0, 0.05), mat_idx=0, uv_scale=1.4)

# 2. Semicircular projecting stone arch ring + raised keystone over the culvert opening (r = 0.56, center z = 0.96)
arch_pts = [(math.cos(a) * 0.56, -0.04, 0.96 + math.sin(a) * 0.56) for a in [math.pi * (1.0 - i / 12.0) for i in range(13)]]
add_tube(bm, uv_layer, arch_pts, (0.12, 0.24), segs=8, samples=13, mat_idx=0)
add_box(bm, uv_layer, (0.20, 0.52, 0.26), (0.0, -0.04, 1.54), mat_idx=0, bevel=0.014, uv_scale=1.8)

# 3. 7 heavy vertical forged-iron sewer bars & 2 horizontal tie bars (genuinely open see-through!)
for i in range(7):
    bx = -0.42 + i * 0.14
    z_top = 0.96 + math.sqrt(max(0.0, 0.54**2 - bx**2))
    add_tube(bm, uv_layer, [(bx, -0.06, 0.08), (bx, -0.06, z_top)], 0.018, segs=6, samples=2, mat_idx=1)
for sz in (0.48, 0.96):
    add_box(bm, uv_layer, (1.12, 0.036, 0.032), (0.0, -0.06, sz), mat_idx=1, uv_scale=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="sewer_entrance",
        materials=[
            {"name": "tp_sew_stone", "rgba": [0.38, 0.38, 0.37, 1.0], "roughness": 0.90},
            {"name": "tp_sew_iron",  "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_sew_stone": "stone_dark",
            "tp_sew_iron":  "iron_forged",
        },
        size_units=225,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
