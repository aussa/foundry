from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Swiveling dock/quarry heavy timber crane: crossed timber base frame with 4 diagonal braces, tall vertical mast,
# angled jib boom, top pulley wheel, rope cable, and hanging forged iron lifting hook
# 1. Crossed heavy timber base (1.40 x 1.40) + vertical mast (z = 0..2.40)
add_box(bm, uv_layer, (1.40, 0.22, 0.16), (0.0, 0.0, 0.08), mat_idx=0, bevel=0.010, uv_scale=1.5)
add_box(bm, uv_layer, (0.22, 1.40, 0.16), (0.0, 0.0, 0.08), mat_idx=0, bevel=0.010, uv_scale=1.5)
add_box(bm, uv_layer, (0.22, 0.22, 2.35), (0.0, 0.0, 1.24), mat_idx=0, bevel=0.012, uv_scale=1.5)
# 4 diagonal timber mast braces
for dx, dy in ((-0.58, 0.0), (0.58, 0.0), (0.0, -0.58), (0.0, 0.58)):
    add_tube(bm, uv_layer, [(dx, dy, 0.14), (dx * 0.16, dy * 0.16, 0.92)], 0.055, segs=6, samples=2, mat_idx=0)

# 2. Angled jib boom projecting forward (-Y) & upward from mast (z=1.35 to y=-1.35, z=2.45) + top tie beam
add_tube(bm, uv_layer, [(0.0, -0.08, 1.35), (0.0, -1.35, 2.45)], 0.075, segs=6, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(0.0, -0.08, 2.32), (0.0, -1.32, 2.44)], 0.052, segs=6, samples=2, mat_idx=0)
# Iron pivot collar & tip pulley wheel
add_box(bm, uv_layer, (0.26, 0.26, 0.12), (0.0, 0.0, 2.32), mat_idx=1, uv_scale=3.0)
add_tube(bm, uv_layer, [(-0.05, -1.35, 2.45), (0.05, -1.35, 2.45)], 0.11, segs=12, samples=2, mat_idx=1)

# 3. Hoist rope running from mast winch over tip pulley and hanging straight down to a heavy forged iron hook
add_tube(bm, uv_layer, [(0.0, -0.14, 1.15), (0.0, -1.35, 2.55), (0.0, -1.35, 1.10)], 0.018, segs=6, samples=3, mat_idx=2)
hook_pts = [(0.0, -1.35, 1.12), (0.0, -1.35, 0.98), (0.0, -1.42, 0.90), (0.0, -1.36, 0.84), (0.0, -1.28, 0.88)]
add_tube(bm, uv_layer, hook_pts, 0.020, segs=6, samples=8, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="crane_wood",
        materials=[
            {"name": "tp_crn_wood", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.82},
            {"name": "tp_crn_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_crn_rope", "rgba": [0.70, 0.58, 0.38, 1.0], "roughness": 0.88, "tint": [0.80, 0.68, 0.46]},
        ],
        donor_map={
            "tp_crn_wood": "wood_dark",
            "tp_crn_iron": "iron_forged",
            "tp_crn_rope": "wicker_woven",
        },
        size_units=255,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
