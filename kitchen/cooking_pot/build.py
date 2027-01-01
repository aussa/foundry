from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Heavy copper/iron cooking pot with fitted domed lid, brass lid handle, and twin side loop handles
POT = [
    (0.112, 0.000, 0), (0.128, 0.014, 0), (0.132, 0.125, 0), (0.138, 0.135, 0),
    (0.138, 0.145, 0), (0.126, 0.148, 1), (0.100, 0.172, 1), (0.042, 0.184, 1), (0.006, 0.186, 1),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in POT], segs=20, mat_fn=lambda i: POT[i][2], u_fn=3.0)

# Lid arch handle on top
add_tube(bm, uv_layer, [(-0.032, 0.0, 0.182), (-0.024, 0.0, 0.214), (0.024, 0.0, 0.214), (0.032, 0.0, 0.182)], 0.006, segs=6, samples=8, mat_idx=2)

# Twin side loop handles (+X and -X)
for sx in (1.0, -1.0):
    add_tube(bm, uv_layer, [(sx * 0.130, -0.028, 0.115), (sx * 0.168, -0.024, 0.125), (sx * 0.168, 0.024, 0.125), (sx * 0.130, 0.028, 0.115)], 0.007, segs=6, samples=8, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cooking_pot",
        materials=[
            {"name": "tp_cpot_copper", "rgba": [0.76, 0.40, 0.20, 1.0], "roughness": 0.34, "metallic": 0.85, "tint": [0.90, 0.52, 0.30], "wrap": "mirror"},
            {"name": "tp_cpot_lid",    "rgba": [0.78, 0.44, 0.22, 1.0], "roughness": 0.32, "metallic": 0.85, "tint": [0.94, 0.58, 0.34], "wrap": "mirror"},
            {"name": "tp_cpot_iron",   "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
        ],
        donor_map={
            "tp_cpot_copper": "gold_ornate",
            "tp_cpot_lid":    "gold_ornate",
            "tp_cpot_iron":   "iron_forged",
        },
        size_units=34,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
