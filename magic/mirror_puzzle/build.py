from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rotatable Zelda dungeon light-reflecting puzzle mirror: stepped circular stone turntable base,
# ornate gilded & carved stone upright frame, polished reflective silver mirror plate, and rear stone/iron push handles
# 1. Stepped circular stone turntable pedestal (z = 0..0.28)
add_lathe(bm, uv_layer, [(0.002, 0.0), (0.56, 0.0), (0.54, 0.14), (0.44, 0.16), (0.42, 0.28), (0.002, 0.28)], segs=18, mat_idx=0)
# 2. Upright stone/gold mirror frame resting on the turntable (z = 0.28..1.66)
add_box(bm, uv_layer, (0.96, 0.22, 0.12), (0.0, 0.0, 0.34), mat_idx=0, bevel=0.012, uv_scale=1.5)
for sx in (-0.42, 0.42):
    add_box(bm, uv_layer, (0.14, 0.20, 1.24), (sx, 0.0, 0.96), mat_idx=0, bevel=0.012, uv_scale=1.5)
# Crowned ornate gold pediment top
add_box(bm, uv_layer, (1.02, 0.24, 0.14), (0.0, 0.0, 1.62), mat_idx=1, bevel=0.014, uv_scale=2.0)
add_sphere(bm, uv_layer, (0.0, 0.0, 1.74), 0.085, segs=10, rings=6, mat_idx=1)

# 3. Polished reflective silver mirror plate inside the frame (facing -Y) + ornate gold inner bezel
add_box(bm, uv_layer, (0.72, 0.04, 1.18), (0.0, -0.02, 0.98), mat_idx=2, uv_scale=2.0)
add_box(bm, uv_layer, (0.78, 0.08, 1.24), (0.0,  0.03, 0.98), mat_idx=1, uv_scale=2.0)

# 4. Rear push-handle bar on +Y for rotating the puzzle mirror
add_tube(bm, uv_layer, [(-0.28, 0.10, 0.92), (-0.28, 0.30, 0.92), (0.28, 0.30, 0.92), (0.28, 0.10, 0.92)], 0.024, segs=8, samples=8, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mirror_puzzle",
        materials=[
            {"name": "tp_mpuz_stone",  "rgba": [0.40, 0.39, 0.38, 1.0], "roughness": 0.88},
            {"name": "tp_mpuz_gold",   "rgba": [0.80, 0.64, 0.22, 1.0], "roughness": 0.28, "metallic": 0.90},
            {"name": "tp_mpuz_mirror", "rgba": [0.86, 0.92, 0.96, 1.0], "roughness": 0.04, "metallic": 0.98},
        ],
        donor_map={
            "tp_mpuz_stone":  "stone_dark",
            "tp_mpuz_gold":   "gold_ornate",
            "tp_mpuz_mirror": "glass_smooth",
        },
        size_units=180,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
