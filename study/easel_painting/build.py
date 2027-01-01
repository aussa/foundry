from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Standing wooden artist's A-frame tripod easel with rear support leg, ledge shelf, and stretched canvas resting on the ledge
# Front two A-frame legs (tilted slightly backward from y=0.20 at floor to y=-0.04 at top z=1.55)
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.34, 0.20, 0.0), (sx * 0.04, -0.04, 1.55)], 0.020, segs=6, samples=2, mat_idx=0)
# Rear hinged tripod leg
add_tube(bm, uv_layer, [(0.0, -0.52, 0.0), (0.0, -0.04, 1.52)], 0.019, segs=6, samples=2, mat_idx=0)
# Top hinge block connecting all 3 legs
add_box(bm, uv_layer, (0.14, 0.07, 0.07), (0.0, -0.04, 1.52), mat_idx=0, uv_scale=3.0)
# Horizontal crossbar & canvas ledge shelf (z = 0.72, y = 0.09)
add_box(bm, uv_layer, (0.64, 0.036, 0.036), (0.0, 0.088, 0.72), mat_idx=0, uv_scale=2.0)
add_box(bm, uv_layer, (0.68, 0.075, 0.026), (0.0, 0.130, 0.725), mat_idx=0, uv_scale=2.0)
# Lower stretcher bar between front legs
add_box(bm, uv_layer, (0.58, 0.028, 0.030), (0.0, 0.145, 0.34), mat_idx=0, uv_scale=2.0)
# Rear tie chain/bar preventing splay
add_tube(bm, uv_layer, [(0.0, 0.12, 0.50), (0.0, -0.35, 0.50)], 0.008, segs=5, samples=2, mat_idx=0)

# Stretched framed canvas resting directly on the ledge shelf (z = 0.738 to 1.38) and leaning at the easel's angle
tilt = math.atan2(0.24, 1.55)  # ~8.8 deg backward lean
ct, st = math.cos(tilt), math.sin(tilt)
cy_base, cz_base = 0.128, 0.738
cw, ch, cd = 0.56, 0.64, 0.024

def add_tilted_box(size, lx, ly, lz, mat_idx):
    # Local (lx, ly, lz) relative to bottom-center of canvas
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * size[0] + lx
        py = v.co.y * size[1] + ly
        pz = v.co.z * size[2] + lz
        wy = py * ct - pz * st + cy_base
        wz = py * st + pz * ct + cz_base
        v.co = Vector((px, wy, wz))
    faces = list({f for v in verts for f in v.link_faces})
    for f in faces:
        f.material_index = mat_idx
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.z * 2.0)

# Canvas backing + cream linen surface
add_tilted_box((cw, cd, ch), 0.0, 0.0, ch * 0.5, mat_idx=1)
# Painted landscape hints (sky, green hill, warm sun) on front face (+Y)
add_tilted_box((cw - 0.04, 0.004, ch * 0.45), 0.0, cd * 0.5 + 0.002, ch * 0.72, mat_idx=2)
add_tilted_box((cw - 0.04, 0.004, ch * 0.40), 0.0, cd * 0.5 + 0.002, ch * 0.25, mat_idx=3)
# Top wooden clamp holding the canvas against the easel mast
add_tilted_box((0.08, 0.05, 0.04), 0.0, -0.01, ch + 0.015, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="easel_painting",
        materials=[
            {"name": "tp_easel_wood",   "rgba": [0.42, 0.26, 0.14, 1.0], "roughness": 0.76},
            {"name": "tp_easel_canvas", "rgba": [0.88, 0.84, 0.76, 1.0], "roughness": 0.88, "tint": [0.94, 0.90, 0.82]},
            {"name": "tp_easel_sky",    "rgba": [0.36, 0.52, 0.68, 1.0], "roughness": 0.80, "tint": [0.42, 0.62, 0.82]},
            {"name": "tp_easel_hill",   "rgba": [0.24, 0.42, 0.20, 1.0], "roughness": 0.82, "tint": [0.28, 0.50, 0.24]},
        ],
        donor_map={
            "tp_easel_wood":   "wood_plank",
            "tp_easel_canvas": "ceramic_cream",
            "tp_easel_sky":    "ceramic_cream",
            "tp_easel_hill":   "ceramic_cream",
        },
        size_units=158,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
