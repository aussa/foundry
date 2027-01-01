from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Iconic Zelda Sheikah Gossip Stone: rounded-top tapered standing monolith with carved Sheikah Eye, 3 upper lashes & teardrop on the front (-Y)
# 1. Stepped stone base & rounded tapered monolith body (elliptical cross-section, wider in X than Y)
prof = [
    (0.002, 0.00),
    (0.38,  0.00),
    (0.36,  0.14),
    (0.33,  0.48),
    (0.30,  0.86),
    (0.24,  1.12),
    (0.14,  1.24),
    (0.002, 1.28),
]
add_lathe(bm, uv_layer, prof, segs=18, mat_idx=0, scale_y=0.62)

# 2. Carved Sheikah Eye emblem inlaid on the front face (-Y ≈ -0.205, z ≈ 0.72)
fy = -0.202
cz = 0.72
# Upper & lower curved eyelids
up_lid = [(-0.14, fy + 0.015, cz), (-0.07, fy - 0.008, cz + 0.058), (0.0, fy - 0.012, cz + 0.072), (0.07, fy - 0.008, cz + 0.058), (0.14, fy + 0.015, cz)]
lo_lid = [(-0.14, fy + 0.015, cz), (-0.07, fy - 0.008, cz - 0.052), (0.0, fy - 0.012, cz - 0.065), (0.07, fy - 0.008, cz - 0.052), (0.14, fy + 0.015, cz)]
add_tube(bm, uv_layer, up_lid, 0.012, segs=6, samples=9, mat_idx=1)
add_tube(bm, uv_layer, lo_lid, 0.012, segs=6, samples=9, mat_idx=1)
# Glowing iris ring & pupil
add_sphere(bm, uv_layer, (0.0, fy - 0.008, cz), 0.044, segs=12, rings=6, scale=(1.0, 0.35, 1.0), mat_idx=1)
# 3 upward triangular eyelashes
for lx, dx, dz in ((-0.07, -0.03, 0.065), (0.0, 0.0, 0.078), (0.07, 0.03, 0.065)):
    add_tube(bm, uv_layer, [(lx, fy - 0.008, cz + 0.062), (lx + dx, fy - 0.004, cz + 0.062 + dz)], [0.011, 0.003], segs=5, samples=2, mat_idx=1)
# Teardrop below the eye
add_tube(bm, uv_layer, [(0.0, fy - 0.010, cz - 0.095), (0.0, fy - 0.010, cz - 0.175)], [0.005, 0.022], segs=8, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="gossip_stone",
        materials=[
            {"name": "tp_goss_stone", "rgba": [0.40, 0.40, 0.42, 1.0], "roughness": 0.88},
            {"name": "tp_goss_eye",   "rgba": [0.22, 0.82, 0.88, 1.0], "roughness": 0.25, "tint": [0.26, 0.92, 0.96]},
        ],
        donor_map={
            "tp_goss_stone": "stone_dark",
            "tp_goss_eye":   "ceramic_cream",
        },
        size_units=130,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
