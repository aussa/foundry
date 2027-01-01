from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Gravity-draped window curtain hanging from 8 brass curtain rings on a wooden rod, gathered cleanly at waist by a gold tieback
add_tube(bm, uv_layer, [(-0.420, 0.0, 1.620), (0.420, 0.0, 1.620)], 0.016, segs=8, samples=4, mat_idx=0)
for sx in (-0.445, 0.445):
    add_sphere(bm, uv_layer, (sx, 0.0, 1.620), 0.026, segs=8, rings=4, mat_idx=2)

# 8 brass curtain rings looping around the wooden rod and holding the top hem of the curtain
for i in range(8):
    rx = -0.270 + 0.540 * i / 7.0
    ring_pts = [(rx, 0.026 * math.cos(2 * math.pi * k / 10), 1.620 + 0.026 * math.sin(2 * math.pi * k / 10)) for k in range(11)]
    add_tube(bm, uv_layer, ring_pts, 0.004, segs=5, samples=11, mat_idx=2, cap_start=False, cap_end=False)

# Gravity-draped pleated curtain hanging from z=1.595 (attached to rings) down to floor z=0.0, cinched at z=0.64
CURT = [
    (0.285, 0.000, 1), (0.255, 0.280, 1), (0.145, 0.560, 1),
    (0.112, 0.640, 2), (0.118, 0.680, 2),
    (0.185, 0.960, 1), (0.265, 1.320, 1), (0.295, 1.595, 1),
]
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / 18), (0.042 + 0.018 * math.cos(6 * 2 * math.pi * k / 18)) * math.sin(2 * math.pi * k / 18), z)) for k in range(18)]
    for r, z, _ in CURT
]
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: CURT[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 1, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="curtain_drape",
        materials=[
            {"name": "tp_curt_wood",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_curt_cloth", "rgba": [0.56, 0.16, 0.18, 1.0], "roughness": 0.86, "tint": [0.66, 0.18, 0.20], "wrap": "mirror"},
            {"name": "tp_curt_gold",  "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.36, "metallic": 0.78},
        ],
        donor_map={
            "tp_curt_wood":  "wood_dark",
            "tp_curt_cloth": "ceramic_cream",
            "tp_curt_gold":  "gold_ornate",
        },
        size_units=165,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
