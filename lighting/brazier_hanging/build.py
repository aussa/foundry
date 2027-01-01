from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Chain-suspended iron fire bowl: hollow forged iron bowl, glowing embers, 3 suspension chains meeting at top ceiling ring
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.050, 0.000), (0.185, 0.035), (0.265, 0.125), (0.285, 0.195), (0.305, 0.210)],
    wall_thickness=0.016, floor_z=0.050, segs=18, mat_fn=0, u_fn=2.0,
)
# Glowing embers nestled cleanly inside the hollow iron bowl (zero leaking through bowl walls!)
add_lathe(bm, uv_layer, [(0.165, 0.085), (0.195, 0.145), (0.115, 0.195), (0.010, 0.212)], segs=14, mat_fn=1)

# 3 suspension chains rising from rim up to ceiling ring at z = 0.92
for i in range(3):
    a = math.radians(i * 120 + 30)
    add_tube(bm, uv_layer, [(0.285 * math.cos(a), 0.285 * math.sin(a), 0.200), (0.015 * math.cos(a), 0.015 * math.sin(a), 0.920)], 0.008, segs=5, samples=6, mat_idx=0)
# Top hanging iron ring
r_pts = [(0.042 * math.cos(2 * math.pi * k / 10), 0.0, 0.955 + 0.042 * math.sin(2 * math.pi * k / 10)) for k in range(11)]
add_tube(bm, uv_layer, r_pts, 0.008, segs=6, samples=11, mat_idx=0, cap_start=False, cap_end=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="brazier_hanging",
        materials=[
            {"name": "tp_bhang_iron",   "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.85},
            {"name": "tp_bhang_embers", "rgba": [0.88, 0.30, 0.08, 1.0], "roughness": 0.80, "tint": [0.96, 0.34, 0.10]},
        ],
        donor_map={
            "tp_bhang_iron":   "iron_forged",
            "tp_bhang_embers": "crust_golden",
        },
        size_units=100,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
