from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Blacksmith/carpenter hammer resting flat: contoured wooden handle + forged iron head with flat face and cross-peen
# Contoured oval wooden handle along X
h_x = [-0.180, -0.155, -0.090, -0.020, 0.060, 0.125, 0.155]
h_ry = [0.014, 0.018, 0.015, 0.014, 0.016, 0.017, 0.013]
h_rz = [0.011, 0.014, 0.012, 0.011, 0.013, 0.014, 0.010]
h_rings = [
    [bm.verts.new((x, ry * math.cos(2 * math.pi * k / 10), 0.022 + rz * math.sin(2 * math.pi * k / 10))) for k in range(10)]
    for x, ry, rz in zip(h_x, h_ry, h_rz)
]
connect_rings(bm, uv_layer, h_rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, h_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, h_rings[-1], 0)

# Forged iron head perpendicular to handle (along Y) at x = 0.122
# Center eye block
add_box(bm, uv_layer, (0.044, 0.056, 0.044), (0.122, 0.000, 0.022), mat_idx=1, bevel=0.004, uv_scale=3.0)
# Flat striking face (+Y)
add_box(bm, uv_layer, (0.038, 0.038, 0.038), (0.122, 0.044, 0.022), mat_idx=1, bevel=0.004, uv_scale=3.0)
# Tapered cross-peen wedge (-Y)
peen_y = [-0.028, -0.052, -0.074]
peen_rx = [0.020, 0.014, 0.004]
peen_rz = [0.020, 0.020, 0.019]
p_rings = [
    [
        bm.verts.new((0.122 + rx, y, 0.022 + rz)),
        bm.verts.new((0.122 - rx, y, 0.022 + rz)),
        bm.verts.new((0.122 - rx, y, 0.022 - rz)),
        bm.verts.new((0.122 + rx, y, 0.022 - rz)),
    ]
    for y, rx, rz in zip(peen_y, peen_rx, peen_rz)
]
connect_rings(bm, uv_layer, p_rings, 1)
cap_ring(bm, uv_layer, p_rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="hammer",
        materials=[
            {"name": "tp_hammer_wood", "rgba": [0.50, 0.32, 0.16, 1.0], "roughness": 0.78},
            {"name": "tp_hammer_iron", "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.40, "metallic": 0.86},
        ],
        donor_map={
            "tp_hammer_wood": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_hammer_iron": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
