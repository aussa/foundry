from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Roasted whole chicken/fowl: plump golden-brown body with twin drumsticks and tucked wings
BODY_PROF = [
    (0.014, -0.115), (0.056, -0.095), (0.082, -0.045), (0.088, 0.010),
    (0.076,  0.068), (0.048,  0.105), (0.016,  0.118),
]
rings = [
    [bm.verts.new((x, r * 0.92 * math.cos(2 * math.pi * k / 16), 0.074 + r * 0.84 * math.sin(2 * math.pi * k / 16))) for k in range(16)]
    for r, x in BODY_PROF
]
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Twin drumsticks on +X end (left and right)
for sy in (1.0, -1.0):
    d_prof = [
        (0.010, 0.010, 0), (0.030, 0.042, 0), (0.026, 0.082, 0), (0.012, 0.112, 0),
        (0.008, 0.115, 1), (0.012, 0.140, 1), (0.006, 0.148, 1),
    ]
    d_rings = [
        [bm.verts.new((0.020 + d * 0.85, sy * (0.064 + r * math.cos(2 * math.pi * k / 10)), 0.055 + d * 0.45 + r * math.sin(2 * math.pi * k / 10))) for k in range(10)]
        for r, d, _ in d_prof
    ]
    connect_rings(bm, uv_layer, d_rings, mat_fn=lambda i: d_prof[i][2], flip=(sy < 0))
    cap_ring(bm, uv_layer, d_rings[0], 0, flip=(sy > 0))
    cap_ring(bm, uv_layer, d_rings[-1], 1, flip=(sy < 0))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="roast_poultry",
        materials=[
            {"name": "tp_poultry_skin", "rgba": [0.72, 0.42, 0.16, 1.0], "roughness": 0.40},
            {"name": "tp_poultry_bone", "rgba": [0.92, 0.88, 0.80, 1.0], "roughness": 0.65},
        ],
        donor_map={
            "tp_poultry_skin": ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
            "tp_poultry_bone": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
        },
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
