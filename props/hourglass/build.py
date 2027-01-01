from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Brass-framed sandglass with translucent glass bulb and a golden sand pyramid on the bottom only.
def add_plate(z0, flip_z=False):
    prof = [(0.068, 0.000), (0.072, 0.006), (0.064, 0.014), (0.056, 0.020)]
    if flip_z:
        prof = [(r, 0.020 - z) for r, z in reversed(prof)]
    add_lathe(bm, uv_layer, [(r, z0 + z) for r, z in prof], segs=18, mat_fn=0, u_fn=2.0)

add_plate(0.000, flip_z=False)
add_plate(0.240, flip_z=True)

# 3 slender turned brass pillars around the perimeter
for i in range(3):
    a = math.radians(i * 120 + 30)
    px, py = 0.054 * math.cos(a), 0.054 * math.sin(a)
    add_tube(bm, uv_layer, [(px, py, 0.018), (px, py, 0.130), (px, py, 0.242)], [0.007, 0.005, 0.007, 0.005, 0.007], segs=6, samples=5, mat_idx=0)

# Smooth pinched glass hourglass bulbs
GLASS_PROF = [
    (0.042, 0.020), (0.046, 0.046), (0.040, 0.082), (0.022, 0.112),
    (0.008, 0.130),
    (0.022, 0.148), (0.040, 0.178), (0.046, 0.214), (0.042, 0.240),
]
add_lathe(bm, uv_layer, GLASS_PROF, segs=20, mat_fn=1, u_fn=2.0)

# Golden sand pyramid resting on the bottom inside the lower bulb
SAND_PYR = [(0.039, 0.021), (0.038, 0.032), (0.024, 0.058), (0.010, 0.084), (0.002, 0.096)]
add_lathe(bm, uv_layer, SAND_PYR, segs=16, mat_fn=2, u_fn=2.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="hourglass",
        materials=[
            {"name": "tp_hglass_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.85},
            {"name": "tp_hglass_glass", "rgba": [0.82, 0.92, 0.96, 1.0], "roughness": 0.06, "alpha": 0.28, "ior": 1.50},
            {"name": "tp_hglass_sand",  "rgba": [0.88, 0.74, 0.44, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_hglass_brass": "gold_ornate",
            "tp_hglass_glass": "glass_smooth",
            "tp_hglass_sand":  "cheese_yellow",
        },
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
