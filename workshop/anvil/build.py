from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Blacksmith anvil mounted on a heavy tree-stump base with iron band
# Stump base (0.00 to 0.44m)
STUMP_PROF = [
    (0.245, 0.000, 1),
    (0.220, 0.070, 1),
    (0.202, 0.240, 1),
    (0.206, 0.360, 0),
    (0.212, 0.364, 0),
    (0.212, 0.402, 0),
    (0.204, 0.406, 1),
    (0.202, 0.440, 1),
]
SEGS = 14
st_rings = [
    [bm.verts.new((r * (1.0 + 0.03 * math.sin(5 * 2 * math.pi * k / SEGS)) * math.cos(2 * math.pi * k / SEGS),
                   r * (1.0 + 0.03 * math.sin(5 * 2 * math.pi * k / SEGS)) * math.sin(2 * math.pi * k / SEGS), z))
     for k in range(SEGS)]
    for r, z, _ in STUMP_PROF
]
connect_rings(bm, uv_layer, st_rings, mat_fn=lambda i: STUMP_PROF[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, st_rings[0], 1, flip=True)
cap_ring(bm, uv_layer, st_rings[-1], 2)

# Anvil foot, waist, and working face
add_box(bm, uv_layer, (0.340, 0.190, 0.055), (0.000, 0.0, 0.468), mat_idx=0, bevel=0.008, uv_scale=2.5)
add_box(bm, uv_layer, (0.210, 0.125, 0.135), (0.000, 0.0, 0.562), mat_idx=0, bevel=0.008, uv_scale=2.5)
add_box(bm, uv_layer, (0.380, 0.155, 0.105), (-0.020, 0.0, 0.680), mat_idx=0, bevel=0.006, uv_scale=2.5)

# Tapered conical anvil horn extending +X from the body
horn_x = [0.165, 0.240, 0.320, 0.400, 0.455]
horn_ry = [0.072, 0.056, 0.038, 0.020, 0.006]
horn_rz = [0.052, 0.044, 0.032, 0.018, 0.006]
horn_cz = [0.680, 0.686, 0.694, 0.702, 0.708]
h_rings = [
    [bm.verts.new((x, ry * math.cos(2 * math.pi * k / 10), cz + rz * math.sin(2 * math.pi * k / 10))) for k in range(10)]
    for x, ry, rz, cz in zip(horn_x, horn_ry, horn_rz, horn_cz)
]
connect_rings(bm, uv_layer, h_rings, 0)
cap_ring(bm, uv_layer, h_rings[-1], 0)

# Heel overhang on -X
add_box(bm, uv_layer, (0.110, 0.135, 0.070), (-0.255, 0.0, 0.698), mat_idx=0, bevel=0.005, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="anvil",
        materials=[
            {"name": "tp_anvil_iron",  "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.42, "metallic": 0.86},
            {"name": "tp_anvil_bark",  "rgba": [0.36, 0.24, 0.14, 1.0], "roughness": 0.88},
            {"name": "tp_anvil_stump", "rgba": [0.58, 0.42, 0.26, 1.0], "roughness": 0.82},
        ],
        donor_map={
            "tp_anvil_iron":  ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
            "tp_anvil_bark":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_anvil_stump": ["/res/Stage/R_SP107/R02_00.arc", "model.bmd", "Z_Wood"],
        },
        size_units=85,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
