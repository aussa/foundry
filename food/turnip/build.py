from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# White/purple turnip with smooth graceful rounded bulb tapering cleanly to a slender curved taproot tail
PROFILE = [
    (0.002, 0.000, 0), (0.005, 0.016, 0), (0.012, 0.032, 0), (0.034, 0.048, 0),
    (0.052, 0.068, 0), (0.058, 0.092, 1), (0.052, 0.116, 1), (0.034, 0.132, 1), (0.012, 0.140, 1),
]
add_lathe(bm, uv_layer, [(r, z) for r, z, _ in PROFILE], segs=20, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)

for i in range(4):
    a = math.radians(i * 90 + 20)
    rad = Vector((math.cos(a), math.sin(a), 0.0))
    tan = Vector((-math.sin(a), math.cos(a), 0.0))
    p0 = Vector((0.0, 0.0, 0.136)) + rad * 0.006
    mid = p0 + rad * 0.030 + Vector((0.0, 0.0, 0.036))
    tip = p0 + rad * 0.062 + Vector((0.0, 0.0, 0.056))
    add_card(bm, uv_layer, p0, mid + tan * 0.016, tip, mid - tan * 0.016, 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="turnip",
        materials=[
            {"name": "tp_turnip_white",  "rgba": [0.92, 0.90, 0.84, 1.0], "roughness": 0.62},
            {"name": "tp_turnip_purple", "rgba": [0.56, 0.24, 0.46, 1.0], "roughness": 0.58},
            {"name": "tp_turnip_leaf",   "rgba": [0.22, 0.52, 0.18, 1.0], "roughness": 0.70},
        ],
        donor_map={
            "tp_turnip_white":  ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_turnip_purple": ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
            "tp_turnip_leaf":   ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_Leaf"],
        },
        size_units=20,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
