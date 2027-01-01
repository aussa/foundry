from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed Ordon/Castle Town village postbox (1.36m tall): stepped stone base, fluted dark-wood post with curved knee braces,
# iron-strapped crimson letterbox with hinged door, hooded mail slot, golden winged-letter emblem, side mail flag, and pitched shingled roof with brass finial!
# 1. Stepped stone base plinth (z = 0..0.14) & wooden post with 2 curved corbel braces (z = 0.14..0.82)
add_box(bm, uv_layer, (0.30, 0.30, 0.10), (0.0, 0.0, 0.05), mat_idx=4, bevel=0.012, uv_scale=2.0)
add_box(bm, uv_layer, (0.22, 0.22, 0.06), (0.0, 0.0, 0.13), mat_idx=4, bevel=0.008, uv_scale=2.0)
add_box(bm, uv_layer, (0.11, 0.11, 0.68), (0.0, 0.0, 0.50), mat_idx=0, bevel=0.008, uv_scale=2.0)
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.05, 0.0, 0.62), (sx * 0.16, 0.0, 0.80)], 0.022, segs=6, samples=2, mat_idx=0)
# Supporting wooden shelf under the letterbox
add_box(bm, uv_layer, (0.40, 0.32, 0.036), (0.0, 0.0, 0.82), mat_idx=0, bevel=0.006, uv_scale=2.5)

# 2. Crimson letterbox body (z = 0.84..1.20) with forged iron corner straps
add_box(bm, uv_layer, (0.34, 0.26, 0.36), (0.0, 0.0, 1.02), mat_idx=1, bevel=0.008, uv_scale=2.5)
for sx in (-0.17, 0.17):
    for sy in (-0.13, 0.13):
        add_box(bm, uv_layer, (0.024, 0.024, 0.36), (sx, sy, 1.02), mat_idx=2, uv_scale=4.0)

# Front (-Y) details: hooded dark mail slot, brass door handle & golden winged-letter crest emblem
add_box(bm, uv_layer, (0.22, 0.016, 0.034), (0.0, -0.132, 1.12), mat_idx=2, uv_scale=4.0)
add_box(bm, uv_layer, (0.24, 0.036, 0.014), (0.0, -0.142, 1.142), mat_idx=2, uv_scale=4.0)  # rain hood
add_box(bm, uv_layer, (0.12, 0.014, 0.080), (0.0, -0.134, 0.99), mat_idx=3, bevel=0.003, uv_scale=4.0)  # gold envelope emblem
for sx in (-1.0, 1.0):
    add_tube(bm, uv_layer, [(sx * 0.06, -0.136, 0.99), (sx * 0.11, -0.136, 1.02)], [0.012, 0.004], segs=5, samples=2, mat_idx=3)  # wings
add_sphere(bm, uv_layer, (0.12, -0.140, 0.93), 0.014, segs=8, rings=5, mat_idx=3)  # brass knob

# 3. Side pivoting brass/red mail flag on +X side
add_tube(bm, uv_layer, [(0.175, 0.0, 0.96), (0.195, 0.0, 1.12)], 0.007, segs=6, samples=2, mat_idx=3)
add_box(bm, uv_layer, (0.010, 0.065, 0.045), (0.195, -0.030, 1.10), mat_idx=3, uv_scale=4.0)

# 4. Overhanging pitched dark-wood roof with ridge beam & brass finial orb (z = 1.18..1.36)
for side in (-1.0, 1.0):
    ang = math.radians(-side * 30.0)
    ca, sa = math.cos(ang), math.sin(ang)
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * 0.26
        py = v.co.y * 0.36
        pz = v.co.z * 0.034
        v.co = Vector((px * ca - pz * sa + side * 0.11, py, px * sa + pz * ca + 1.24))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = 0
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.y * 3.0)
add_box(bm, uv_layer, (0.045, 0.38, 0.045), (0.0, 0.0, 1.31), mat_idx=0, uv_scale=3.0)
add_sphere(bm, uv_layer, (0.0, 0.0, 1.355), 0.024, segs=8, rings=5, mat_idx=3)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="mailbox",
        materials=[
            {"name": "tp_mbox_wood",  "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_mbox_red",   "rgba": [0.64, 0.15, 0.14, 1.0], "roughness": 0.72, "tint": [0.76, 0.18, 0.18]},
            {"name": "tp_mbox_iron",  "rgba": [0.18, 0.19, 0.22, 1.0], "roughness": 0.46, "metallic": 0.86},
            {"name": "tp_mbox_brass", "rgba": [0.84, 0.68, 0.24, 1.0], "roughness": 0.28, "metallic": 0.90},
            {"name": "tp_mbox_stone", "rgba": [0.42, 0.41, 0.39, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_mbox_wood":  "wood_dark",
            "tp_mbox_red":   "ceramic_cream",
            "tp_mbox_iron":  "iron_forged",
            "tp_mbox_brass": "gold_ornate",
            "tp_mbox_stone": "stone_dark",
        },
        size_units=138,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
