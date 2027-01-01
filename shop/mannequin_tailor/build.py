from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tailor's padded torso dress form mannequin on a turned dark-wood tripod stand
# 1. Turned central wooden pole + tripod feet
pole_prof = [
    (0.002, 0.080),
    (0.036, 0.080),
    (0.040, 0.140),
    (0.022, 0.180),
    (0.020, 0.760),
    (0.032, 0.790),
    (0.002, 0.790),
]
add_lathe(bm, uv_layer, pole_prof, segs=12, mat_fn=0)
# 3 splayed tripod legs connecting central hub (z=0.12) to floor (z=0)
for i in range(3):
    a = math.radians(30 + i * 120)
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(ca * 0.028, sa * 0.028, 0.13), (ca * 0.16, sa * 0.16, 0.055), (ca * 0.24, sa * 0.24, 0.014)], [0.016, 0.014, 0.012], segs=6, samples=3, mat_idx=0)

# 2. Padded linen torso bust (elliptical cross-section: wider in X than Y, tapered at waist, flared at hips & shoulders)
torso_prof = [
    # (rx, ry, z)
    (0.145, 0.105, 0.78),
    (0.165, 0.118, 0.88),
    (0.130, 0.095, 1.02),  # waist
    (0.148, 0.110, 1.15),  # ribcage
    (0.175, 0.122, 1.28),  # bust / chest
    (0.190, 0.098, 1.38),  # shoulders
    (0.085, 0.068, 1.44),  # collar base
    (0.056, 0.056, 1.48),  # neck
]
rings = []
segs = 16
for rx, ry, z in torso_prof:
    rings.append([bm.verts.new((math.cos(2 * math.pi * k / segs) * rx, math.sin(2 * math.pi * k / segs) * ry, z)) for k in range(segs)])
connect_rings(bm, uv_layer, rings, 1)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# 3. Turned wooden neck finial cap on top
finial_prof = [(0.002, 1.48), (0.058, 1.48), (0.052, 1.505), (0.022, 1.525), (0.030, 1.555), (0.014, 1.585), (0.002, 1.595)]
add_lathe(bm, uv_layer, finial_prof, segs=12, mat_fn=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mannequin_tailor",
        materials=[
            {"name": "tp_manq_wood",  "rgba": [0.32, 0.19, 0.11, 1.0], "roughness": 0.68},
            {"name": "tp_manq_linen", "rgba": [0.84, 0.78, 0.66, 1.0], "roughness": 0.88, "tint": [0.90, 0.84, 0.72]},
        ],
        donor_map={
            "tp_manq_wood":  "wood_dark",
            "tp_manq_linen": "ceramic_cream",
        },
        size_units=160,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
