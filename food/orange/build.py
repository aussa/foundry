from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Slightly oblate citrus body with subtle radial segments
PROFILE = [
    (0.004, 0.002), (0.018, 0.000), (0.036, 0.008), (0.047, 0.024),
    (0.051, 0.044), (0.049, 0.064), (0.040, 0.080), (0.024, 0.090),
    (0.010, 0.092), (0.004, 0.088),
]
SEGS = 20
rings = []
for r, z in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        rib = 1.0 + 0.018 * math.cos(10 * a) * math.sin(math.pi * z / 0.092)
        ring.append(bm.verts.new((r * rib * math.cos(a), r * rib * math.sin(a), z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Small green calyx button & short stem at top
calyx_prof = [(0.009, 0.088), (0.011, 0.092), (0.005, 0.096), (0.003, 0.104)]
c_rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / 6), r * math.sin(2 * math.pi * k / 6), z)) for k in range(6)]
    for r, z in calyx_prof
]
connect_rings(bm, uv_layer, c_rings, 1)
cap_ring(bm, uv_layer, c_rings[-1], 1)

# Citrus leaf curving off the stem
add_card(bm, uv_layer, (0.004, 0.0, 0.096), (0.028, 0.014, 0.108), (0.052, 0.002, 0.098), (0.028, -0.014, 0.106), 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="orange",
        materials=[
            {"name": "tp_orange_skin",  "rgba": [0.92, 0.45, 0.08, 1.0], "roughness": 0.55},
            {"name": "tp_orange_calyx", "rgba": [0.28, 0.42, 0.16, 1.0], "roughness": 0.75},
            {"name": "tp_orange_leaf",  "rgba": [0.20, 0.48, 0.18, 1.0], "roughness": 0.65},
        ],
        donor_map={
            "tp_orange_skin":  ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
            "tp_orange_calyx": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_orange_leaf":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_Leaf"],
        },
        size_units=11,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
