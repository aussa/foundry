from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Carved wooden chess board with alternating light/dark squares and distinct detailed pieces:
# King (cross finial), Queen (coronet & orb), Rook (crenellated turret), Bishop (mitered head), Knight (horse head!), and Pawn
add_box(bm, uv_layer, (0.360, 0.360, 0.024), (0.0, 0.0, 0.012), mat_idx=0, uv_scale=2.5)

sq = 0.038
x0 = -4 * sq + sq * 0.5
y0 = -4 * sq + sq * 0.5
for r in range(8):
    for c in range(8):
        mat = 1 if (r + c) % 2 == 0 else 2
        add_box(bm, uv_layer, (sq - 0.001, sq - 0.001, 0.003), (x0 + c * sq, y0 + r * sq, 0.0255), mat_idx=mat, uv_scale=4.0)

def shift_rings(rings, px, py):
    for ring in rings:
        for v in ring:
            v.co.x += px
            v.co.y += py

def add_chess_piece(col, row, mat_idx, kind, face_dir=1.0):
    px = x0 + col * sq
    py = y0 + row * sq
    z0 = 0.027
    if kind == "king":
        prof = [(0.002, z0), (0.0135, z0), (0.0125, z0+0.006), (0.007, z0+0.015), (0.0055, z0+0.040), (0.011, z0+0.044), (0.007, z0+0.048), (0.010, z0+0.056), (0.002, z0+0.058)]
        shift_rings(add_lathe(bm, uv_layer, prof, segs=10, mat_fn=mat_idx), px, py)
        # Cross finial on top
        add_box(bm, uv_layer, (0.003, 0.003, 0.011), (px, py, z0 + 0.063), mat_idx=mat_idx, uv_scale=6.0)
        add_box(bm, uv_layer, (0.009, 0.003, 0.003), (px, py, z0 + 0.065), mat_idx=mat_idx, uv_scale=6.0)
    elif kind == "queen":
        prof = [(0.002, z0), (0.013, z0), (0.012, z0+0.006), (0.0065, z0+0.015), (0.005, z0+0.037), (0.0105, z0+0.041), (0.0065, z0+0.046), (0.0105, z0+0.053), (0.002, z0+0.054)]
        shift_rings(add_lathe(bm, uv_layer, prof, segs=10, mat_fn=mat_idx), px, py)
        add_sphere(bm, uv_layer, (px, py, z0 + 0.057), 0.0038, segs=8, rings=5, mat_idx=mat_idx)
    elif kind == "rook":
        prof = [(0.002, z0), (0.0125, z0), (0.0115, z0+0.006), (0.0075, z0+0.014), (0.007, z0+0.036), (0.0105, z0+0.039), (0.0105, z0+0.044), (0.002, z0+0.044)]
        shift_rings(add_lathe(bm, uv_layer, prof, segs=10, mat_fn=mat_idx), px, py)
        # 4 crenellation merlons on top
        for a_deg in (0, 90, 180, 270):
            a = math.radians(a_deg)
            add_box(bm, uv_layer, (0.0045, 0.0045, 0.005), (px + math.cos(a)*0.0078, py + math.sin(a)*0.0078, z0 + 0.0465), mat_idx=mat_idx, uv_scale=6.0)
    elif kind == "bishop":
        prof = [(0.002, z0), (0.012, z0), (0.011, z0+0.005), (0.006, z0+0.014), (0.005, z0+0.032), (0.009, z0+0.035), (0.006, z0+0.038), (0.0085, z0+0.045), (0.003, z0+0.052), (0.002, z0+0.054)]
        shift_rings(add_lathe(bm, uv_layer, prof, segs=10, mat_fn=mat_idx), px, py)
    elif kind == "knight":
        # Turned base + sculpted arched horse neck & snout facing face_dir (+Y or -Y)
        base_p = [(0.002, z0), (0.0125, z0), (0.0115, z0+0.006), (0.0085, z0+0.014), (0.002, z0+0.015)]
        shift_rings(add_lathe(bm, uv_layer, base_p, segs=10, mat_fn=mat_idx), px, py)
        add_tube(bm, uv_layer, [(px, py - face_dir*0.002, z0+0.013), (px, py - face_dir*0.004, z0+0.030), (px, py + face_dir*0.002, z0+0.042), (px, py + face_dir*0.011, z0+0.037)], [0.008, 0.0068, 0.0062, 0.0035], segs=6, samples=4, mat_idx=mat_idx)
        # 2 little horse ears
        for sx in (-0.003, 0.003):
            add_box(bm, uv_layer, (0.0022, 0.0028, 0.006), (px + sx, py - face_dir*0.001, z0 + 0.047), mat_idx=mat_idx, uv_scale=6.0)
    else:  # pawn
        prof = [(0.002, z0), (0.0105, z0), (0.0095, z0+0.005), (0.005, z0+0.013), (0.0042, z0+0.024), (0.0072, z0+0.027), (0.0045, z0+0.029), (0.002, z0+0.030)]
        shift_rings(add_lathe(bm, uv_layer, prof, segs=10, mat_fn=mat_idx), px, py)
        add_sphere(bm, uv_layer, (px, py, z0 + 0.0345), 0.0058, segs=8, rings=5, mat_idx=mat_idx)

# Mid-game arrangement with every piece type represented on both sides
for col, row, kind in ((4, 0, "king"), (3, 1, "queen"), (0, 0, "rook"), (2, 1, "bishop"), (5, 2, "knight"), (4, 3, "pawn"), (1, 2, "pawn")):
    add_chess_piece(col, row, 1, kind, face_dir=1.0)
for col, row, kind in ((4, 7, "king"), (3, 6, "queen"), (7, 7, "rook"), (5, 6, "bishop"), (2, 5, "knight"), (3, 4, "pawn"), (6, 5, "pawn")):
    add_chess_piece(col, row, 2, kind, face_dir=-1.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chess_board",
        materials=[
            {"name": "tp_chess_frame", "rgba": [0.28, 0.16, 0.09, 1.0], "roughness": 0.68},
            {"name": "tp_chess_light", "rgba": [0.84, 0.76, 0.60, 1.0], "roughness": 0.60, "tint": [0.92, 0.85, 0.70]},
            {"name": "tp_chess_dark",  "rgba": [0.22, 0.13, 0.08, 1.0], "roughness": 0.62, "tint": [0.34, 0.20, 0.12]},
        ],
        donor_map={
            "tp_chess_frame": "wood_dark",
            "tp_chess_light": "ceramic_cream",
            "tp_chess_dark":  "wood_dark",
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
