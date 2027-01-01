from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tapered wooden-stave tavern ale mug: genuinely empty/hollow all the way down to the bottom,
# with two iron hoops and a curved wooden D-handle.
# (r, z, mat_idx) -> 0: wood (outer + inner walls), 1: iron band
PROFILE = [
    (0.056, 0.000, 0),
    (0.059, 0.012, 0),
    (0.059, 0.022, 1), (0.062, 0.024, 1), (0.062, 0.042, 1), (0.058, 0.044, 0),
    (0.056, 0.090, 0),
    (0.053, 0.122, 1), (0.056, 0.124, 1), (0.056, 0.142, 1), (0.052, 0.144, 0),
    (0.051, 0.166, 0),
    (0.049, 0.172, 0),
    (0.043, 0.172, 0),
    (0.042, 0.160, 0),
    (0.046, 0.090, 0),
    (0.048, 0.016, 0),
]
SEGS = 16
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z, _ in PROFILE
]
connect_rings(
    bm, uv_layer, rings,
    mat_fn=lambda i: PROFILE[i][2],
    u_fn=2.0,
    v_fn=lambda i, m: (i / 16.0, (i + 1) / 16.0),
)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Curved D-handle on +X side
side = Vector((0.0, 1.0, 0.0))
h_ctrl = [
    (0.050, 0.142),
    (0.088, 0.146),
    (0.104, 0.118),
    (0.102, 0.072),
    (0.084, 0.036),
    (0.054, 0.032),
]
pts = sample_curve([(x, 0.0, z) for x, z in h_ctrl], 12)
h_rings = []
for i, p in enumerate(pts):
    tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == len(pts) - 1 else pts[i + 1] - pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    h_rings.append([
        bm.verts.new(p + nrm * (0.009 * math.cos(2 * math.pi * k / 6)) + side * (0.011 * math.sin(2 * math.pi * k / 6)))
        for k in range(6)
    ])
connect_rings(bm, uv_layer, h_rings, 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="ale_mug",
        materials=[
            {"name": "tp_mug_wood", "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_mug_iron", "rgba": [0.28, 0.29, 0.31, 1.0], "roughness": 0.42, "metallic": 0.80},
        ],
        donor_map={
            "tp_mug_wood": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_mug_iron": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
        },
        size_units=18,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
