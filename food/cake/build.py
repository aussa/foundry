from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Layered celebration cake: sponge base, creamy frosting drip layer, and ring of 6 red berries on top
# Bottom cake tier
add_lathe(bm, uv_layer, [(0.115, 0.000), (0.118, 0.068), (0.114, 0.072)], segs=22, mat_fn=0, u_fn=3.0)
# Frosting cap + upper tier
add_lathe(bm, uv_layer, [(0.120, 0.068), (0.122, 0.084), (0.114, 0.090)], segs=22, mat_fn=1, u_fn=3.0)
add_lathe(bm, uv_layer, [(0.076, 0.090), (0.078, 0.142), (0.074, 0.148)], segs=20, mat_fn=1, u_fn=2.0)

# Ring of 6 berries + 1 center berry on top
def add_berry(cx, cy, cz, r=0.011):
    prof = [(r * 0.3, -r), (r, 0.0), (r * 0.3, r)]
    rings = [
        [bm.verts.new((cx + rad * math.cos(2 * math.pi * k / 7), cy + rad * math.sin(2 * math.pi * k / 7), cz + dz)) for k in range(7)]
        for rad, dz in prof
    ]
    connect_rings(bm, uv_layer, rings, 2)
    cap_ring(bm, uv_layer, rings[0], 2, flip=True)
    cap_ring(bm, uv_layer, rings[-1], 2)

add_berry(0.0, 0.0, 0.156, 0.013)
for k in range(6):
    a = 2 * math.pi * k / 6
    add_berry(0.054 * math.cos(a), 0.054 * math.sin(a), 0.154, 0.010)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cake",
        materials=[
            {"name": "tp_cake_sponge",   "rgba": [0.84, 0.64, 0.34, 1.0], "roughness": 0.84},
            {"name": "tp_cake_frosting", "rgba": [0.96, 0.93, 0.86, 1.0], "roughness": 0.48},
            {"name": "tp_cake_berry",    "rgba": [0.82, 0.14, 0.18, 1.0], "roughness": 0.36},
        ],
        donor_map={
            "tp_cake_sponge":   ["/res/Object/SnowSoup.arc", "y2ndsoup.bmd", "W_2ndSoup"],
            "tp_cake_frosting": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_cake_berry":    ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
        },
        size_units=24,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
