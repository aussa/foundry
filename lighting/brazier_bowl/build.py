from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tripod iron fire brazier: 3 splayed forged iron legs, circular reinforcement ring, hollow fire bowl, and glowing embers
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.060, 0.560), (0.195, 0.590), (0.275, 0.680), (0.295, 0.760), (0.315, 0.775)],
    wall_thickness=0.018, floor_z=0.610, segs=18, mat_fn=0, u_fn=2.0,
)
# 3 splayed iron tripod legs + mid support ring
for i in range(3):
    a = math.radians(i * 120 + 30)
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.320 * ca, 0.320 * sa, 0.000), (0.240 * ca, 0.240 * sa, 0.420), (0.220 * ca, 0.220 * sa, 0.650)], 0.018, segs=6, samples=6, mat_idx=0)
r_pts = [(0.245 * math.cos(2 * math.pi * k / 18), 0.245 * math.sin(2 * math.pi * k / 18), 0.360) for k in range(19)]
add_tube(bm, uv_layer, r_pts, 0.012, segs=6, samples=19, mat_idx=0, cap_start=False, cap_end=False)

# Mound of dark charcoal & glowing embers inside the hollow bowl
add_lathe(bm, uv_layer, [(0.240, 0.640), (0.210, 0.720), (0.110, 0.780), (0.010, 0.795)], segs=14, mat_fn=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="brazier_bowl",
        materials=[
            {"name": "tp_braz_iron",   "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.48, "metallic": 0.84},
            {"name": "tp_braz_embers", "rgba": [0.88, 0.30, 0.08, 1.0], "roughness": 0.80, "tint": [0.96, 0.34, 0.10]},
        ],
        donor_map={
            "tp_braz_iron":   "iron_forged",
            "tp_braz_embers": "crust_golden",
        },
        size_units=80,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
