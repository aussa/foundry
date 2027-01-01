from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Fortune-teller's mystical crystal ball: turned dark-wood & brass claw pedestal cradling a translucent glass orb with a glowing ethereal violet-cyan core
# 1. Turned dark-wood pedestal base (z = 0..0.095)
base_prof = [(0.002, 0.0), (0.088, 0.0), (0.084, 0.020), (0.056, 0.042), (0.048, 0.075), (0.064, 0.095), (0.002, 0.095)]
add_lathe(bm, uv_layer, base_prof, segs=16, mat_idx=0)

# 2. 4 curved ornate brass claws rising from the pedestal to cradle the crystal orb (center z = 0.185, r = 0.095)
for i in range(4):
    a = math.radians(45 + i * 90)
    ca, sa = math.cos(a), math.sin(a)
    claw_pts = [
        (ca * 0.058, sa * 0.058, 0.090),
        (ca * 0.092, sa * 0.092, 0.128),
        (ca * 0.100, sa * 0.100, 0.172),
        (ca * 0.092, sa * 0.092, 0.205),
    ]
    add_tube(bm, uv_layer, claw_pts, [0.011, 0.009, 0.007, 0.003], segs=6, samples=6, mat_idx=1)

# 3. Translucent outer glass crystal orb + glowing mystical inner ethereal core
add_sphere(bm, uv_layer, (0.0, 0.0, 0.185), 0.095, segs=18, rings=12, mat_idx=2)
add_sphere(bm, uv_layer, (0.0, 0.0, 0.185), 0.042, segs=12, rings=8, scale=(1.1, 0.85, 1.0), mat_idx=3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="crystal_ball",
        materials=[
            {"name": "tp_cbal_wood",  "rgba": [0.28, 0.16, 0.09, 1.0], "roughness": 0.68},
            {"name": "tp_cbal_brass", "rgba": [0.82, 0.64, 0.22, 1.0], "roughness": 0.28, "metallic": 0.90},
            {"name": "tp_cbal_glass", "rgba": [0.82, 0.90, 0.98, 0.30], "roughness": 0.04, "alpha": 0.30, "ior": 1.54},
            {"name": "tp_cbal_core",  "rgba": [0.56, 0.32, 0.94, 1.0], "roughness": 0.15, "tint": [0.64, 0.38, 0.98]},
        ],
        donor_map={
            "tp_cbal_wood":  "wood_dark",
            "tp_cbal_brass": "gold_ornate",
            "tp_cbal_glass": "glass_smooth",
            "tp_cbal_core":  "ceramic_cream",
        },
        size_units=29,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
