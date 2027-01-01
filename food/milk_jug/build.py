from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ceramic milk pitcher: hollow cream-glazed body, flared pouring lip, and curved ceramic handle
PROFILE = [
    (0.052, 0.000), (0.068, 0.025), (0.078, 0.075), (0.072, 0.130),
    (0.050, 0.172), (0.052, 0.208), (0.060, 0.224), (0.054, 0.226),
    (0.044, 0.205), (0.044, 0.168), (0.062, 0.120), (0.062, 0.040),
]
add_lathe(bm, uv_layer, PROFILE, segs=18, mat_fn=0, u_fn=2.0)

# Curved ceramic handle on -X side
side = Vector((0.0, 1.0, 0.0))
h_ctrl = [(-0.048, 0.200), (-0.095, 0.205), (-0.112, 0.165), (-0.104, 0.115), (-0.072, 0.092)]
pts = sample_curve([(x, 0.0, z) for x, z in h_ctrl], 12)
h_rings = []
for i, p in enumerate(pts):
    tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == len(pts) - 1 else pts[i + 1] - pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    h_rings.append([bm.verts.new(p + nrm * (0.007 * math.cos(2 * math.pi * k / 6)) + side * (0.010 * math.sin(2 * math.pi * k / 6))) for k in range(6)])
connect_rings(bm, uv_layer, h_rings, 0, flip=True)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="milk_jug",
        materials=[
            {"name": "tp_mjug_ceramic", "rgba": [0.90, 0.86, 0.78, 1.0], "roughness": 0.36},
        ],
        donor_map={
            "tp_mjug_ceramic": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=23,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
