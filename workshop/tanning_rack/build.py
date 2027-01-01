from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wooden A-frame tanning rack with a stretched tanned animal hide lashed taut to the frame with 8 rope cords
# 1. Slanted timber frame (leaning back slightly from y=0.22 at floor to y=-0.10 at top z=1.42) + 2 rear support legs
for sx in (-0.54, 0.54):
    add_tube(bm, uv_layer, [(sx, 0.22, 0.0), (sx, -0.10, 1.42)], 0.032, segs=8, samples=2, mat_idx=0)
    add_tube(bm, uv_layer, [(sx, -0.58, 0.0), (sx, -0.06, 1.24)], 0.026, segs=8, samples=2, mat_idx=0)
# Top & bottom horizontal cross-poles
add_tube(bm, uv_layer, [(-0.62, -0.06, 1.26), (0.62, -0.06, 1.26)], 0.028, segs=8, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(-0.62,  0.17, 0.22), (0.62,  0.17, 0.22)], 0.028, segs=8, samples=2, mat_idx=0)

# 2. Stretched tanned hide suspended in the plane of the slanted frame (y(z) = 0.22 - 0.32 * (z / 1.42))
def frame_y(z):
    return 0.22 - 0.32 * (z / 1.42)

# Organic hide polygon (8 outer corners stretched toward the frame)
hide_pts = [
    ( 0.00, 1.12), ( 0.36, 1.10), ( 0.38, 0.74), ( 0.36, 0.38),
    ( 0.00, 0.36), (-0.36, 0.38), (-0.38, 0.74), (-0.36, 1.10),
]
nf = len(hide_pts)
vf = [bm.verts.new((x, frame_y(z) - 0.006, z)) for (x, z) in hide_pts]
vb = [bm.verts.new((x, frame_y(z) + 0.006, z)) for (x, z) in hide_pts]
cf = bm.verts.new((0.0, frame_y(0.74) - 0.008, 0.74))
cb = bm.verts.new((0.0, frame_y(0.74) + 0.008, 0.74))
for i in range(nf):
    j = (i + 1) % nf
    for face_v in ((cf, vf[i], vf[j]), (cb, vb[j], vb[i]), (vb[i], vf[i], vf[j], vb[j])):
        f = bm.faces.new(face_v)
        f.material_index = 1
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.z * 2.0)

# 3. 8 taut rope lashing cords tying the hide corners directly to the timber poles
ties = [
    (( 0.36, frame_y(1.10), 1.10), ( 0.54, frame_y(1.22), 1.22)),
    ((-0.36, frame_y(1.10), 1.10), (-0.54, frame_y(1.22), 1.22)),
    (( 0.00, frame_y(1.12), 1.12), ( 0.00, frame_y(1.26), 1.26)),
    (( 0.38, frame_y(0.74), 0.74), ( 0.54, frame_y(0.74), 0.74)),
    ((-0.38, frame_y(0.74), 0.74), (-0.54, frame_y(0.74), 0.74)),
    (( 0.36, frame_y(0.38), 0.38), ( 0.54, frame_y(0.24), 0.24)),
    ((-0.36, frame_y(0.38), 0.38), (-0.54, frame_y(0.24), 0.24)),
    (( 0.00, frame_y(0.36), 0.36), ( 0.00, frame_y(0.22), 0.22)),
]
for p0, p1 in ties:
    add_tube(bm, uv_layer, [p0, p1], 0.006, segs=5, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="tanning_rack",
        materials=[
            {"name": "tp_tan_wood", "rgba": [0.38, 0.25, 0.14, 1.0], "roughness": 0.82},
            {"name": "tp_tan_hide", "rgba": [0.68, 0.48, 0.30, 1.0], "roughness": 0.86, "tint": [0.78, 0.56, 0.36]},
            {"name": "tp_tan_rope", "rgba": [0.74, 0.64, 0.44, 1.0], "roughness": 0.88, "tint": [0.82, 0.72, 0.50]},
        ],
        donor_map={
            "tp_tan_wood": "wood_plank",
            "tp_tan_hide": "ceramic_cream",
            "tp_tan_rope": "wicker_woven",
        },
        size_units=145,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
