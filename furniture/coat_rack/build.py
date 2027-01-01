from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Standing wooden coat tree: 4 arched tripod feet, turned central pole, and 4 curved brass coat hooks near the top
add_tube(bm, uv_layer, [(0.0, 0.0, 0.080), (0.0, 0.0, 1.720)], [0.036, 0.026], segs=12, samples=5, mat_idx=0)
add_sphere(bm, uv_layer, (0.0, 0.0, 1.745), 0.036, segs=10, rings=5, mat_idx=1)
# 4 curved feet at base & 4 curved brass coat hooks at top
for i in range(4):
    a = math.radians(i * 90 + 45)
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.02 * ca, 0.02 * sa, 0.220), (0.14 * ca, 0.14 * sa, 0.075), (0.26 * ca, 0.26 * sa, 0.014)], 0.018, segs=8, samples=6, mat_idx=0)
    add_tube(bm, uv_layer, [(0.02 * ca, 0.02 * sa, 1.560), (0.11 * ca, 0.11 * sa, 1.595), (0.13 * ca, 0.13 * sa, 1.665)], 0.007, segs=6, samples=6, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="coat_rack",
        materials=[
            {"name": "tp_crack_wood",  "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_crack_brass", "rgba": [0.80, 0.62, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_crack_wood":  "wood_dark",
            "tp_crack_brass": "gold_ornate",
        },
        size_units=178,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
