from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Small plump tied burlap flour sack with cinched rope neck and flared top ears
PROFILE = [
    (0.088, 0.000, 0), (0.118, 0.018, 0), (0.132, 0.068, 0), (0.128, 0.132, 0),
    (0.104, 0.190, 0), (0.066, 0.232, 0), (0.044, 0.252, 1), (0.046, 0.264, 1),
    (0.044, 0.272, 0), (0.070, 0.305, 0), (0.056, 0.320, 0), (0.016, 0.296, 0),
]
SEGS = 18
rings = []
for r, z, _ in PROFILE:
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        # Creased folds near top, slightly slumped oval base
        fold = 1.0 + (0.10 * math.cos(5 * a) if z > 0.24 else 0.04 * math.sin(3 * a))
        ring.append(bm.verts.new((r * 1.12 * fold * math.cos(a), r * 0.90 * fold * math.sin(a), z)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: PROFILE[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="flour_bag",
        materials=[
            {"name": "tp_flour_sack", "rgba": [0.84, 0.78, 0.66, 1.0], "roughness": 0.88},
            {"name": "tp_flour_rope", "rgba": [0.50, 0.36, 0.20, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_flour_sack": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_flour_rope": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=32,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
