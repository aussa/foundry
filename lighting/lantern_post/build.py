from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tall cast-iron Castle Town streetlamp post: stepped pedestal base, fluted pole, scrolled arm, and hanging glass lantern
POST = [
    (0.185, 0.000), (0.195, 0.060), (0.145, 0.140), (0.120, 0.420),
    (0.085, 0.500), (0.062, 1.450), (0.075, 1.500), (0.052, 1.560), (0.044, 2.650), (0.062, 2.720), (0.014, 2.820),
]
add_lathe(bm, uv_layer, POST, segs=12, mat_fn=0, u_fn=2.0)

# Curved iron lantern arm extending +X from z = 2.48
add_tube(bm, uv_layer, [(0.040, 0.0, 2.48), (0.280, 0.0, 2.68), (0.500, 0.0, 2.64), (0.520, 0.0, 2.52)], 0.018, segs=6, samples=10, mat_idx=0)
# Hanging lantern at (0.520, 0.0, 2.18..2.52)
l_prof = [(0.080, 2.18), (0.115, 2.22), (0.125, 2.42), (0.145, 2.44), (0.040, 2.52)]
l_rings = [[bm.verts.new((0.520 + r * math.cos(2 * math.pi * k / 6), r * math.sin(2 * math.pi * k / 6), z)) for k in range(6)] for r, z in l_prof]
connect_rings(bm, uv_layer, l_rings, mat_fn=lambda i: 1 if i == 1 else 0)
cap_ring(bm, uv_layer, l_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, l_rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="lantern_post",
        materials=[
            {"name": "tp_lpost_iron",  "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.44, "metallic": 0.86},
            {"name": "tp_lpost_glass", "rgba": [0.98, 0.88, 0.60, 1.0], "roughness": 0.12, "alpha": 0.40, "ior": 1.50, "tint": [1.0, 0.90, 0.62]},
        ],
        donor_map={
            "tp_lpost_iron":  "iron_forged",
            "tp_lpost_glass": "glass_smooth",
        },
        size_units=285,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
