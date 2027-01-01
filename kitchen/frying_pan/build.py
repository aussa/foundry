from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Cast-iron skillet with sloped sides, slight lip, and long forged handle
PROFILE = [
    (0.118, 0.000),
    (0.125, 0.006),
    (0.145, 0.044),
    (0.150, 0.050),
    (0.140, 0.051),
    (0.120, 0.014),
]
SEGS = 20
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z in PROFILE
]
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1)

# Slight helper tab on -X rim
add_box(bm, uv_layer, (0.028, 0.052, 0.010), (-0.154, 0.0, 0.046), mat_idx=0, bevel=0.002, uv_scale=3.0)

# Long forged handle extending +X and rising slightly
h_pts = sample_curve([
    (0.142, 0.0, 0.044),
    (0.210, 0.0, 0.056),
    (0.285, 0.0, 0.072),
    (0.355, 0.0, 0.084),
], 8)
up = Vector((0.0, 0.0, 1.0))
h_rings = []
for i, p in enumerate(h_pts):
    tang = (h_pts[1] - h_pts[0] if i == 0 else (h_pts[-1] - h_pts[-2] if i == len(h_pts) - 1 else h_pts[i + 1] - h_pts[i - 1])).normalized()
    side = tang.cross(up).normalized()
    nrm = side.cross(tang).normalized()
    w = 0.017 if i in (0, len(h_pts) - 1) else 0.013
    t = 0.0055
    h_rings.append([
        bm.verts.new(p + side * w + nrm * t),
        bm.verts.new(p - side * w + nrm * t),
        bm.verts.new(p - side * w - nrm * t),
        bm.verts.new(p + side * w - nrm * t),
    ])
connect_rings(bm, uv_layer, h_rings, 0)
cap_ring(bm, uv_layer, h_rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="frying_pan",
        materials=[
            {"name": "tp_pan_iron",   "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.44, "metallic": 0.85},
            {"name": "tp_pan_inside", "rgba": [0.14, 0.14, 0.15, 1.0], "roughness": 0.55, "metallic": 0.75},
        ],
        donor_map={
            "tp_pan_iron":   ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
            "tp_pan_inside": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=48,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
