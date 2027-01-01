from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate ceremonial temple offering pedestal bowl: carved stone & gold fluted pedestal supporting a genuinely hollow wide gilded offering basin
# 1. Stepped stone & gold pedestal stem (z = 0..0.44)
ped_prof = [
    (0.002, 0.00), (0.20, 0.00), (0.19, 0.05), (0.14, 0.09),
    (0.075, 0.14), (0.068, 0.34), (0.11, 0.40), (0.085, 0.44), (0.002, 0.44),
]
add_lathe(bm, uv_layer, ped_prof, segs=14, mat_idx=0)
# Gold collar rings on pedestal
for rz, rr in ((0.14, 0.084), (0.38, 0.112)):
    add_lathe(bm, uv_layer, [(rr, rz - 0.015), (rr + 0.008, rz), (rr, rz + 0.015)], segs=14, mat_idx=1, cap_bot=False, cap_top=False)

# 2. Genuinely hollow wide ceremonial offering basin (z = 0.42..0.60)
bowl_outer = [
    (0.085, 0.42),
    (0.180, 0.46),
    (0.255, 0.52),
    (0.280, 0.58),
    (0.295, 0.60),
]
add_hollow_lathe(bm, uv_layer, bowl_outer, wall_thickness=0.018, floor_z=0.45, segs=18, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="offering_bowl",
        materials=[
            {"name": "tp_obwl_stone", "rgba": [0.42, 0.41, 0.39, 1.0], "roughness": 0.86},
            {"name": "tp_obwl_gold",  "rgba": [0.82, 0.66, 0.24, 1.0], "roughness": 0.28, "metallic": 0.90},
        ],
        donor_map={
            "tp_obwl_stone": "stone_dark",
            "tp_obwl_gold":  "gold_ornate",
        },
        size_units=62,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
