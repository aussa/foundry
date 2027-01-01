from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Round alchemy potion flask with flat base, bulbous red glass body, neck ring, flared lip, and cork stopper
# (r, z, mat_idx) -> 0: potion/glass, 1: brass collar, 2: cork
PROFILE = [
    (0.032, 0.000, 0),
    (0.048, 0.010, 0),
    (0.064, 0.036, 0),
    (0.068, 0.066, 0),
    (0.060, 0.096, 0),
    (0.042, 0.118, 0),
    (0.022, 0.130, 1),
    (0.025, 0.136, 1),
    (0.021, 0.142, 0),
    (0.020, 0.162, 0),
    (0.028, 0.170, 0),
    (0.026, 0.176, 0),
    (0.018, 0.174, 2),
    (0.018, 0.186, 2),
    (0.020, 0.204, 2),
    (0.016, 0.208, 2),
]
SEGS = 18
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z, _ in PROFILE
]
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="potion_round",
        materials=[
            {"name": "tp_potion_glass",  "rgba": [0.76, 0.14, 0.14, 1.0], "roughness": 0.18},
            {"name": "tp_potion_collar", "rgba": [0.74, 0.56, 0.20, 1.0], "roughness": 0.32, "metallic": 0.80},
            {"name": "tp_potion_cork",   "rgba": [0.56, 0.38, 0.22, 1.0], "roughness": 0.88},
        ],
        donor_map={
            "tp_potion_glass":  ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_potion_collar": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_potion_cork":   ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=21,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
