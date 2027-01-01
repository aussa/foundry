from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Hinged A-frame wooden sidewalk chalkboard menu sign with slate writing panels and fake TP Hylian chalk script on the front
tilt = math.radians(15.0)
ct, st = math.cos(tilt), math.sin(tilt)
h_leg = 0.96
w_board = 0.54

def add_a_box(size, lx, ly, lz, side_sign, mat_idx):
    # side_sign = -1 (front panel leaning toward -Y) or +1 (back panel leaning toward +Y)
    # Pivot at top z = h_leg * ct = 0.927, y = 0
    z_top = h_leg * ct
    ang = side_sign * tilt
    ca, sa = math.cos(ang), math.sin(ang)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * size[0] + lx
        py = v.co.y * size[1] + ly
        pz = v.co.z * size[2] + (lz - h_leg)  # relative to top hinge
        wy = py * ca - pz * sa
        wz = py * sa + pz * ca + z_top
        v.co = Vector((px, wy, wz))
    faces = list({f for v in verts for f in v.link_faces})
    for f in faces:
        f.material_index = mat_idx
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.z * 2.0)

for s_sign in (-1.0, 1.0):
    # Left & right frame stiles
    for sx in (-w_board * 0.5, w_board * 0.5):
        add_a_box((0.042, 0.032, h_leg), sx, 0.0, h_leg * 0.5, s_sign, 0)
    # Top & bottom frame rails
    add_a_box((w_board + 0.042, 0.032, 0.042), 0.0, 0.0, h_leg - 0.021, s_sign, 0)
    add_a_box((w_board + 0.042, 0.032, 0.042), 0.0, 0.0, 0.16, s_sign, 0)
    # Dark slate chalkboard panel
    add_a_box((w_board - 0.02, 0.014, h_leg - 0.22), 0.0, 0.0, 0.55, s_sign, 1)

# Top iron hinges & lower spreader chain/bar connecting the two A-frame halves
for sx in (-0.18, 0.18):
    add_box(bm, uv_layer, (0.04, 0.05, 0.03), (sx, 0.0, h_leg * ct + 0.005), mat_idx=2, uv_scale=4.0)
for sx in (-w_board * 0.5, w_board * 0.5):
    add_tube(bm, uv_layer, [(sx, -0.17, 0.30), (sx, 0.17, 0.30)], 0.006, segs=5, samples=2, mat_idx=2)

# Chalk TP Hylian-style menu glyphs on the front (-Y) slate panel
for row in range(4):
    lz = 0.78 - row * 0.115
    for g in range(5):
        lx = -0.14 + g * 0.070
        add_a_box((0.036, 0.004, 0.010), lx, -0.009, lz, -1.0, 3)
        if (row + g) % 2 == 0:
            add_a_box((0.010, 0.004, 0.032), lx - 0.010, -0.009, lz - 0.012, -1.0, 3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chalkboard_sign",
        materials=[
            {"name": "tp_chalk_wood",  "rgba": [0.38, 0.24, 0.13, 1.0], "roughness": 0.78},
            {"name": "tp_chalk_slate", "rgba": [0.14, 0.16, 0.17, 1.0], "roughness": 0.90, "tint": [0.22, 0.24, 0.26]},
            {"name": "tp_chalk_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.85},
            {"name": "tp_chalk_text",  "rgba": [0.92, 0.90, 0.84, 1.0], "roughness": 0.92, "tint": [0.96, 0.95, 0.90]},
        ],
        donor_map={
            "tp_chalk_wood":  "wood_dark",
            "tp_chalk_slate": "stone_dark",
            "tp_chalk_iron":  "iron_forged",
            "tp_chalk_text":  "ceramic_cream",
        },
        size_units=95,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
