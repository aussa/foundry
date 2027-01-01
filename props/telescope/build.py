from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Brass spyglass telescope on wooden tripod: HOLLOW open brass tube with translucent glass lenses on both ends!
from mathutils import Euler

for i in range(3):
    a = math.radians(i * 120 + 30)
    add_tube(bm, uv_layer, [(0.34 * math.cos(a), 0.34 * math.sin(a), 0.000), (0.04 * math.cos(a), 0.04 * math.sin(a), 1.040)], [0.014, 0.020], segs=8, samples=4, mat_idx=0)
add_lathe(bm, uv_layer, [(0.048, 1.020), (0.048, 1.075), (0.020, 1.112)], segs=12, mat_fn=1)

# Open-ended hollow brass telescope tube angled +22 deg along +X (no end caps so you can see right through!)
add_tube(bm, uv_layer, [(-0.28, 0.0, 1.03), (-0.12, 0.0, 1.095), (0.14, 0.0, 1.200), (0.36, 0.0, 1.290)], [0.016, 0.024, 0.032, 0.042], segs=14, samples=8, mat_idx=1, cap_start=False, cap_end=False)

# Translucent glass lenses fitted at both eyepiece (-0.275) and objective (+0.355) ends
rot_t = Euler((0.0, math.radians(68.0), 0.0), "XYZ").to_matrix()
for pos, lr in (((-0.272, 0.0, 1.033), 0.014), ((0.352, 0.0, 1.287), 0.039)):
    add_sphere(bm, uv_layer, pos, lr, segs=14, rings=5, scale=(1.0, 1.0, 0.18), rot=rot_t, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="telescope",
        materials=[
            {"name": "tp_tele_wood",  "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_tele_brass", "rgba": [0.80, 0.62, 0.22, 1.0], "roughness": 0.26, "metallic": 0.88},
            {"name": "tp_tele_glass", "rgba": [0.80, 0.92, 0.98, 1.0], "roughness": 0.04, "alpha": 0.25, "ior": 1.52},
        ],
        donor_map={
            "tp_tele_wood":  "wood_dark",
            "tp_tele_brass": "gold_ornate",
            "tp_tele_glass": "glass_smooth",
        },
        size_units=135,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
