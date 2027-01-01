from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Smooth gently-curled vertical pinned parchment notice with forged iron tack on front (-Y) and fake Twilight Princess Hylian-style angular script
n_seg = 8
hx = 0.095
z_min, z_max = 0.015, 0.280
thick = 0.003

def curl_y(z):
    # Gentle forward (-Y) curl toward the bottom of the hanging sheet
    t = max(0.0, (z_max - z) / (z_max - z_min))
    return -0.012 * (t ** 2.2)

zs = [z_min + (z_max - z_min) * (i / float(n_seg)) for i in range(n_seg + 1)]
# Build smooth curved solid sheet
fl = [bm.verts.new((-hx, curl_y(z) - thick * 0.5, z)) for z in zs]
fr = [bm.verts.new(( hx, curl_y(z) - thick * 0.5, z)) for z in zs]
bl = [bm.verts.new((-hx, curl_y(z) + thick * 0.5, z)) for z in zs]
br = [bm.verts.new(( hx, curl_y(z) + thick * 0.5, z)) for z in zs]

def make_q(v0, v1, v2, v3):
    f = bm.faces.new((v0, v1, v2, v3))
    f.material_index = 0
    for loop in f.loops:
        loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.z * 3.0)

for i in range(n_seg):
    make_q(fl[i], fr[i], fr[i+1], fl[i+1])  # front (-Y)
    make_q(br[i], bl[i], bl[i+1], br[i+1])  # back (+Y)
    make_q(bl[i], fl[i], fl[i+1], bl[i+1])  # left
    make_q(fr[i], br[i], br[i+1], fr[i+1])  # right
make_q(bl[0], br[0], fr[0], fl[0])          # bottom
make_q(fl[n_seg], fr[n_seg], br[n_seg], bl[n_seg])  # top

def add_note_stroke(gx, gz, sx, sz, rot_deg=0.0):
    y_front = curl_y(gz) - thick * 0.5 - 0.0008
    r = math.radians(rot_deg)
    cr, sr = math.cos(r), math.sin(r)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        ux = v.co.x * sx
        uz = v.co.z * sz
        px = ux * cr - uz * sr + gx
        pz = ux * sr + uz * cr + gz
        py = v.co.y * 0.0012 + y_front
        v.co = Vector((px, py, pz))
    faces = list({f for v in verts for f in v.link_faces})
    for f in faces:
        f.material_index = 1
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 4.0, loop.vert.co.z * 4.0)

# Bold TP Hylian header glyphs on front (-Y)
for g in range(5):
    gx = -0.052 + g * 0.026
    add_note_stroke(gx, 0.232, 0.013, 0.0032, 0.0)
    add_note_stroke(gx - 0.004, 0.228, 0.0032, 0.011, 20.0 if g % 2 == 0 else -20.0)
    add_note_stroke(gx + 0.004, 0.225, 0.008, 0.0028, -15.0)

# 5 rows of TP-style angular rune glyphs on front (-Y)
for row in range(5):
    zr = 0.192 - row * 0.031
    n_g = 8 if row < 4 else 5
    for g in range(n_g):
        gx = -0.064 + g * 0.018
        kind = (row * 3 + g * 5) % 4
        if kind == 0:
            add_note_stroke(gx, zr, 0.0026, 0.012, 18.0)
            add_note_stroke(gx + 0.003, zr + 0.004, 0.008, 0.0024, 0.0)
        elif kind == 1:
            add_note_stroke(gx - 0.002, zr + 0.002, 0.009, 0.0024, 35.0)
            add_note_stroke(gx + 0.002, zr - 0.002, 0.009, 0.0024, -35.0)
        elif kind == 2:
            add_note_stroke(gx, zr + 0.003, 0.010, 0.0024, 0.0)
            add_note_stroke(gx - 0.003, zr - 0.002, 0.0024, 0.009, -12.0)
        else:
            add_note_stroke(gx - 0.003, zr, 0.0024, 0.010, 15.0)
            add_note_stroke(gx + 0.003, zr, 0.0024, 0.010, -15.0)

# Forged iron pin/tack through the top center (domed head on front -Y, pin shaft going back into +Y)
add_tube(bm, uv_layer, [(0.0, -0.008, 0.262), (0.0, 0.016, 0.262)], 0.0032, segs=6, samples=2, mat_idx=2)
add_sphere(bm, uv_layer, (0.0, -0.008, 0.262), 0.0095, segs=10, rings=6, scale=(1.0, 0.45, 1.0), mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="note_pinned",
        materials=[
            {"name": "tp_note_paper", "rgba": [0.85, 0.77, 0.62, 1.0], "roughness": 0.85, "tint": [0.92, 0.85, 0.70]},
            {"name": "tp_note_ink",   "rgba": [0.22, 0.16, 0.12, 1.0], "roughness": 0.88, "tint": [0.28, 0.21, 0.16]},
            {"name": "tp_note_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.85},
        ],
        donor_map={
            "tp_note_paper": "ceramic_cream",
            "tp_note_ink":   "ceramic_cream",
            "tp_note_iron":  "iron_forged",
        },
        size_units=28,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
