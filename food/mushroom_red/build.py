from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Spotted red toadstool mushroom: white stalk, domed red cap, and prominent round white dots across the cap
STEM_PROF = [
    (0.018, 0.000), (0.022, 0.014), (0.017, 0.045), (0.015, 0.082), (0.020, 0.105),
]
add_lathe(bm, uv_layer, STEM_PROF, segs=12, mat_fn=1)

# Domed red cap
CAP_PROF = [
    (0.018, 0.096), (0.056, 0.098), (0.068, 0.104),
    (0.064, 0.124), (0.046, 0.144), (0.022, 0.156), (0.004, 0.160),
]
add_lathe(bm, uv_layer, CAP_PROF, segs=18, mat_fn=0, u_fn=2.0)

# Prominent round white spots sitting cleanly on the surface of the red cap
def add_spot(cx, cy, cz, r=0.009):
    prof = [(r * 0.3, -r * 0.4), (r, 0.0), (r * 0.8, r * 0.5), (r * 0.3, r * 0.7)]
    rings = [
        [bm.verts.new((cx + rad * math.cos(2 * math.pi * k / 8), cy + rad * math.sin(2 * math.pi * k / 8), cz + dz)) for k in range(8)]
        for rad, dz in prof
    ]
    connect_rings(bm, uv_layer, rings, 1)
    cap_ring(bm, uv_layer, rings[0], 1, flip=True)
    cap_ring(bm, uv_layer, rings[-1], 1)

# Center top dot + upper ring of 5 dots + lower ring of 6 dots
add_spot(0.0, 0.0, 0.158, 0.010)
for k in range(5):
    a = 2 * math.pi * k / 5 + 0.3
    add_spot(0.036 * math.cos(a), 0.036 * math.sin(a), 0.146, 0.009)
for k in range(6):
    a = 2 * math.pi * k / 6
    add_spot(0.058 * math.cos(a), 0.058 * math.sin(a), 0.122, 0.008)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mushroom_red",
        materials=[
            {"name": "tp_mush_red",   "rgba": [0.84, 0.14, 0.12, 1.0], "roughness": 0.45},
            {"name": "tp_mush_white", "rgba": [0.95, 0.92, 0.86, 1.0], "roughness": 0.72},
        ],
        donor_map={
            "tp_mush_red":   ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_mush_white": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=16,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
