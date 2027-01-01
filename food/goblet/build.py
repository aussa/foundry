from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate Twilight Princess castle goblet: tiered foot, turned knop stem, fluted gold cup
# (r, z, mat_idx, flute_amp)
PROFILE = [
    (0.048, 0.000, 0, 0.000),
    (0.050, 0.008, 0, 0.000),
    (0.040, 0.018, 0, 0.000),
    (0.018, 0.032, 0, 0.000),
    (0.011, 0.058, 0, 0.000),
    (0.022, 0.072, 1, 0.002),
    (0.011, 0.086, 0, 0.000),
    (0.014, 0.104, 0, 0.000),
    (0.032, 0.118, 0, 0.002),
    (0.048, 0.144, 0, 0.003),
    (0.054, 0.174, 1, 0.001),
    (0.058, 0.200, 0, 0.000),
    (0.061, 0.212, 0, 0.000),
    (0.056, 0.214, 0, 0.000),
    (0.051, 0.196, 2, 0.000),
    (0.036, 0.132, 2, 0.000),
]
SEGS, FLUTES = 20, 10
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
    u_fn=lambda i, m: 3.0 if m == 1 else 2.0,
    v_fn=lambda i, m: (i / 15.0, (i + 1) / 15.0),
)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="goblet",
        materials=[
            {"name": "tp_goblet_gold",   "rgba": [0.80, 0.62, 0.20, 1.0], "roughness": 0.26, "metallic": 0.88},
            {"name": "tp_goblet_band",   "rgba": [0.64, 0.50, 0.24, 1.0], "roughness": 0.35, "metallic": 0.78},
            {"name": "tp_goblet_inside", "rgba": [0.36, 0.28, 0.12, 1.0], "roughness": 0.45, "metallic": 0.70},
        ],
        donor_map={
            "tp_goblet_gold":   ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_goblet_band":   ["/res/Object/K_drock00.arc", "k_droprock01.bmd", "E_lv7fuchi_gold"],
            "tp_goblet_inside": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=22,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
