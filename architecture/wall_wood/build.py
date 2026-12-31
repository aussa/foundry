from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
def add_box(sx, sy, sz, cx, cy, cz, mat_idx=0):
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        v.co.x = v.co.x * sx + cx
        v.co.y = v.co.y * sy + cy
        v.co.z = v.co.z * sz + cz
    for f in bm.faces:
        if all(v in verts for v in f.verts):
            f.material_index = mat_idx
            for lp in f.loops:
                p = lp.vert.co
                n = f.normal
                u, v = (p.x, p.y) if abs(n.z) > 0.5 else ((p.y, p.z) if abs(n.x) > 0.5 else (p.x, p.z))
                lp[uv_layer].uv = (u * 0.8, v * 0.8)

add_box(0.30, 3.0, 0.90, 0.0, 0.0, 0.45, 0)
add_box(0.30, 3.0, 2.00, 0.0, 0.0, 1.90, 1)
add_box(0.36, 3.0, 0.12, 0.0, 0.0, 0.92, 2)
add_box(0.36, 3.0, 0.12, 0.0, 0.0, 1.85, 2)
for y in (-1.42, 0.0, 1.42):
    add_box(0.36, 0.14, 2.90, 0.0, y, 1.45, 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="wall_wood",
        materials=[
            {"name": "tp_wall_stone",   "rgba": [0.45, 0.42, 0.38, 1.0], "roughness": 0.82},
            {"name": "tp_wall_plaster", "rgba": [0.78, 0.72, 0.64, 1.0], "roughness": 0.85},
            {"name": "tp_wall_timber",  "rgba": [0.32, 0.20, 0.12, 1.0], "roughness": 0.75},
        ],
        donor_map={
            "tp_wall_stone":   ["/res/Object/Lv9_mvkai.arc", "lv9_moobkai.bmd", "Q_RengaWallWT"],
            "tp_wall_plaster": ["/res/Stage/R_SP01/R01_00.arc", "model.bmd", "H_tuti_wall"],
            "tp_wall_timber":  ["/res/Stage/R_SP109/R03_00.arc", "model.bmd", "H_wood"],
        },
        size_units=300,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
