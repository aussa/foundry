from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Stacked tavern playing card deck with ornate crimson/gold back + 4 fanned face-up cards with suit drawings (diamonds, hearts, spades, clubs)
cw, cd = 0.062, 0.088

def add_card_box(cx, cy, cz, yaw_deg, lx, ly, sx, sy, sz, mat_idx, rot_local=0.0):
    yaw = math.radians(yaw_deg)
    ca, sa = math.cos(yaw), math.sin(yaw)
    rl = math.radians(rot_local)
    cr, sr = math.cos(rl), math.sin(rl)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        ux, uy = v.co.x * sx, v.co.y * sy
        px = ux * cr - uy * sr + lx
        py = ux * sr + uy * cr + ly
        pz = v.co.z * sz
        v.co = Vector((px * ca - py * sa + cx, px * sa + py * ca + cy, pz + cz))
    faces = list({f for v in verts for f in v.link_faces})
    for f in faces:
        f.material_index = mat_idx
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 6.0, loop.vert.co.y * 6.0)

# 1. Main stacked deck on the left (z=0..0.018) with ornate crimson & gold framed back
dx, dy, dyaw = -0.050, 0.0, 4.0
add_card_box(dx, dy, 0.009, dyaw, 0.0, 0.0, cw, cd, 0.018, 0)
add_card_box(dx, dy, 0.0183, dyaw, 0.0, 0.0, cw - 0.008, cd - 0.010, 0.0006, 1)
# Gold ornate border & center diamond crest on deck back
add_card_box(dx, dy, 0.0188, dyaw, 0.0,  0.032, cw - 0.014, 0.003, 0.0005, 2)
add_card_box(dx, dy, 0.0188, dyaw, 0.0, -0.032, cw - 0.014, 0.003, 0.0005, 2)
add_card_box(dx, dy, 0.0188, dyaw, 0.0,  0.000, 0.018, 0.018, 0.0006, 2, rot_local=45.0)

# 2. 4 fanned FACE-UP cards on the right with visible suit drawings & corner pips!
fanned = [
    (0.026, -0.014, -22.0, 1, "diamond"),
    (0.044, -0.004,  -6.0, 3, "spade"),
    (0.060,  0.006,  12.0, 1, "heart"),
    (0.074,  0.018,  28.0, 3, "club"),
]
for i, (cx, cy, ydeg, smat, suit) in enumerate(fanned):
    zc = i * 0.0018 + 0.0008
    add_card_box(cx, cy, zc, ydeg, 0.0, 0.0, cw, cd, 0.0015, 0)
    zt = zc + 0.0010
    # Top-left & bottom-right corner suit pips
    for sx, sy in ((-0.020, 0.030), (0.020, -0.030)):
        add_card_box(cx, cy, zt, ydeg, sx, sy, 0.008, 0.008, 0.0006, smat, rot_local=45.0)
    # Center suit emblem drawing
    if suit == "diamond":
        add_card_box(cx, cy, zt, ydeg, 0.0, 0.0, 0.022, 0.022, 0.0006, smat, rot_local=45.0)
    elif suit == "spade":
        add_card_box(cx, cy, zt, ydeg, 0.0, 0.004, 0.018, 0.018, 0.0006, smat, rot_local=45.0)
        add_card_box(cx, cy, zt, ydeg, 0.0, -0.010, 0.006, 0.012, 0.0006, smat)
    elif suit == "heart":
        add_card_box(cx, cy, zt, ydeg, -0.007,  0.006, 0.013, 0.013, 0.0006, smat, rot_local=45.0)
        add_card_box(cx, cy, zt, ydeg,  0.007,  0.006, 0.013, 0.013, 0.0006, smat, rot_local=45.0)
        add_card_box(cx, cy, zt, ydeg,  0.000, -0.003, 0.016, 0.016, 0.0006, smat, rot_local=45.0)
    else:  # club
        add_card_box(cx, cy, zt, ydeg,  0.000,  0.009, 0.012, 0.012, 0.0006, smat, rot_local=45.0)
        add_card_box(cx, cy, zt, ydeg, -0.009, -0.002, 0.012, 0.012, 0.0006, smat, rot_local=45.0)
        add_card_box(cx, cy, zt, ydeg,  0.009, -0.002, 0.012, 0.012, 0.0006, smat, rot_local=45.0)
        add_card_box(cx, cy, zt, ydeg,  0.000, -0.012, 0.005, 0.010, 0.0006, smat)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="playing_cards",
        materials=[
            {"name": "tp_card_cream", "rgba": [0.90, 0.85, 0.74, 1.0], "roughness": 0.75, "tint": [0.95, 0.90, 0.80]},
            {"name": "tp_card_red",   "rgba": [0.68, 0.12, 0.12, 1.0], "roughness": 0.65, "tint": [0.80, 0.16, 0.16]},
            {"name": "tp_card_gold",  "rgba": [0.80, 0.64, 0.24, 1.0], "roughness": 0.35, "metallic": 0.78},
            {"name": "tp_card_black", "rgba": [0.14, 0.14, 0.16, 1.0], "roughness": 0.70, "tint": [0.18, 0.18, 0.20]},
        ],
        donor_map={
            "tp_card_cream": "ceramic_cream",
            "tp_card_red":   "ceramic_cream",
            "tp_card_gold":  "gold_band",
            "tp_card_black": "iron_forged",
        },
        size_units=19,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
