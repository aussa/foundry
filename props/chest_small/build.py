from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Small wooden lockbox: rectangular wooden body, domed lid, iron straps, and front brass lockplate
# Lower wooden box
add_box(bm, uv_layer, (0.440, 0.280, 0.190), (0.0, 0.0, 0.095), mat_idx=0, bevel=0.005, uv_scale=2.2)

# Domed wooden lid along X (extruded half-cylinder profile)
LID_SEGS = 8
lid_x = [-0.224, 0.224]
lid_rings = []
for x in lid_x:
    ring = []
    for k in range(LID_SEGS + 1):
        a = math.pi * k / LID_SEGS
        y = 0.144 * math.cos(a)
        z = 0.190 + 0.075 * math.sin(a)
        ring.append(bm.verts.new((x, y, z)))
    lid_rings.append(ring)

# Connect lid top arch
for k in range(LID_SEGS):
    f = bm.faces.new((lid_rings[0][k], lid_rings[1][k], lid_rings[1][k + 1], lid_rings[0][k + 1]))
    f.material_index = 0
    f.smooth = True
    for lp in f.loops:
        lp[uv_layer].uv = (lp.vert.co.x * 2.2 + 0.5, lp.vert.co.y * 2.2 + 0.5)
# Close lid ends
cap_ring(bm, uv_layer, lid_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, lid_rings[1], 0)

# Two vertical iron straps wrapping around the box + lid
for sx in (-0.155, 0.155):
    add_box(bm, uv_layer, (0.032, 0.292, 0.196), (sx, 0.0, 0.098), mat_idx=1, bevel=0.002, uv_scale=3.0)
    add_box(bm, uv_layer, (0.034, 0.270, 0.072), (sx, 0.0, 0.228), mat_idx=1, bevel=0.006, uv_scale=3.0)

# Brass front lockplate & clasp on -Y face
add_box(bm, uv_layer, (0.068, 0.016, 0.072), (0.0, -0.146, 0.175), mat_idx=2, bevel=0.003, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chest_small",
        materials=[
            {"name": "tp_chest_wood",  "rgba": [0.46, 0.28, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_chest_iron",  "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
            {"name": "tp_chest_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.30, "metallic": 0.85},
        ],
        donor_map={
            "tp_chest_wood":  ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
            "tp_chest_iron":  ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "Lv8_LBallSW_060715a"],
            "tp_chest_brass": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
        },
        size_units=45,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
