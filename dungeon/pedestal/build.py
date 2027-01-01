from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved stone temple item/key pedestal: stepped octagonal base, fluted shaft, gold trim collar,
# flared capital, and recessed top offering dish.
# (r, z, mat_idx, flute_amp)
PROFILE = [
    (0.320, 0.000, 0, 0.000),
    (0.320, 0.075, 0, 0.000),
    (0.265, 0.100, 0, 0.000),
    (0.265, 0.165, 0, 0.000),
    (0.205, 0.195, 0, 0.000),
    (0.182, 0.235, 0, 0.010),
    (0.168, 0.560, 0, 0.010),
    (0.175, 0.840, 0, 0.010),
    (0.202, 0.865, 0, 0.000),
    (0.270, 0.945, 0, 0.000),
    (0.305, 1.010, 0, 0.000),
    (0.305, 1.060, 0, 0.000),
    (0.260, 1.060, 0, 0.000),
    (0.220, 1.028, 0, 0.000),
]
SEGS, FLUTES = 16, 8
rings = [
    [
        bm.verts.new((
            (r + amp * math.cos(FLUTES * 2 * math.pi * k / SEGS)) * math.cos(2 * math.pi * k / SEGS),
            (r + amp * math.cos(FLUTES * 2 * math.pi * k / SEGS)) * math.sin(2 * math.pi * k / SEGS),
            z,
        ))
        for k in range(SEGS)
    ]
    for r, z, _, amp in PROFILE
]
connect_rings(
    bm, uv_layer, rings,
    mat_fn=lambda i: PROFILE[i][2],
    u_fn=3.0,
    v_fn=lambda i, m: (i / 15.0, (i + 1) / 15.0),
)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Two closed gold trim collars at base and capital of shaft
add_lathe(bm, uv_layer, [(0.206, 0.192), (0.218, 0.206), (0.206, 0.222)], segs=16, mat_fn=1, u_fn=3.0)
add_lathe(bm, uv_layer, [(0.202, 0.860), (0.216, 0.875), (0.206, 0.892)], segs=16, mat_fn=1, u_fn=3.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pedestal",
        materials=[
            {"name": "tp_pedestal_stone", "rgba": [0.52, 0.50, 0.46, 1.0], "roughness": 0.84},
            {"name": "tp_pedestal_trim",  "rgba": [0.74, 0.58, 0.22, 1.0], "roughness": 0.36, "metallic": 0.72},
        ],
        donor_map={
            "tp_pedestal_stone": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
            "tp_pedestal_trim":  ["/res/Object/K_drock00.arc", "k_droprock01.bmd", "E_lv7fuchi_gold"],
        },
        size_units=106,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
