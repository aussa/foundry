from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Loose stack of 10 slightly askew parchment sheets resting flat on a desk, with fake Twilight Princess Hylian-style angular script on the top sheet
yaws = [0.0, 2.5, -1.8, 3.2, -2.4, 1.5, -3.5, 4.0, -1.2, 6.5]
sheet_h = 0.0028
for i, ydeg in enumerate(yaws):
    yaw = math.radians(ydeg)
    ca, sa = math.cos(yaw), math.sin(yaw)
    dx = math.sin(i * 1.7) * 0.004
    dy = math.cos(i * 2.3) * 0.004
    zc = i * sheet_h + sheet_h * 0.5
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * 0.210
        py = v.co.y * 0.285
        pz = v.co.z * (sheet_h - 0.0004)
        v.co = Vector((px * ca - py * sa + dx, px * sa + py * ca + dy, pz + zc))
    faces = list({f for v in verts for f in v.link_faces})
    mat = 0 if i % 2 == 0 else 1
    for f in faces:
        f.material_index = mat
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.y * 3.0)

# Fake Twilight Princess Hylian-style angular script on the topmost sheet (yaw = 6.5 deg)
top_z = len(yaws) * sheet_h + 0.0005
yaw = math.radians(yaws[-1])
ca, sa = math.cos(yaw), math.sin(yaw)
dx = math.sin((len(yaws) - 1) * 1.7) * 0.004
dy = math.cos((len(yaws) - 1) * 2.3) * 0.004

def add_top_stroke(lx, ly, sx, sy, rot_deg=0.0):
    r = math.radians(rot_deg)
    cr, sr = math.cos(r), math.sin(r)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        ux = v.co.x * sx
        uy = v.co.y * sy
        px = ux * cr - uy * sr + lx
        py = ux * sr + uy * cr + ly
        pz = v.co.z * 0.0008
        v.co = Vector((px * ca - py * sa + dx, px * sa + py * ca + dy, pz + top_z))
    faces = list({f for v in verts for f in v.link_faces})
    for f in faces:
        f.material_index = 2
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 4.0, loop.vert.co.y * 4.0)

# Bold angular Hylian header glyphs
for g in range(5):
    gx = -0.056 + g * 0.028
    add_top_stroke(gx, 0.105, 0.014, 0.0035, 0.0)
    add_top_stroke(gx - 0.004, 0.101, 0.0035, 0.012, 20.0 if g % 2 == 0 else -20.0)
    add_top_stroke(gx + 0.005, 0.098, 0.009, 0.0030, -15.0)

# 6 lines of TP-style angular rune glyphs
for row in range(6):
    ly = 0.068 - row * 0.029
    n_g = 9 if row < 5 else 6
    for g in range(n_g):
        gx = -0.072 + g * 0.018
        kind = (row * 5 + g * 3) % 4
        if kind == 0:
            # Tall angled vertical + top serif
            add_top_stroke(gx, ly, 0.0026, 0.013, 18.0)
            add_top_stroke(gx + 0.003, ly + 0.005, 0.008, 0.0024, 0.0)
        elif kind == 1:
            # Diamond/chevron stroke
            add_top_stroke(gx - 0.002, ly + 0.002, 0.009, 0.0024, 35.0)
            add_top_stroke(gx + 0.002, ly - 0.002, 0.009, 0.0024, -35.0)
        elif kind == 2:
            # Horizontal bar + vertical leg
            add_top_stroke(gx, ly + 0.003, 0.011, 0.0024, 0.0)
            add_top_stroke(gx - 0.003, ly - 0.002, 0.0024, 0.010, -12.0)
        else:
            # Double angular ticks
            add_top_stroke(gx - 0.003, ly, 0.0024, 0.011, 15.0)
            add_top_stroke(gx + 0.003, ly, 0.0024, 0.011, -15.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="parchment_stack",
        materials=[
            {"name": "tp_pstack_light", "rgba": [0.86, 0.79, 0.65, 1.0], "roughness": 0.85, "tint": [0.94, 0.88, 0.74]},
            {"name": "tp_pstack_warm",  "rgba": [0.80, 0.72, 0.58, 1.0], "roughness": 0.86, "tint": [0.86, 0.79, 0.65]},
            {"name": "tp_pstack_ink",   "rgba": [0.22, 0.16, 0.12, 1.0], "roughness": 0.88, "tint": [0.28, 0.21, 0.16]},
        ],
        donor_map={
            "tp_pstack_light": "ceramic_cream",
            "tp_pstack_warm":  "ceramic_cream",
            "tp_pstack_ink":   "ceramic_cream",
        },
        size_units=29,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
