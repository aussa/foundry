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
                lp[uv_layer].uv = (u * 1.5, v * 1.5)

add_box(0.72, 1.45, 0.055, 0.0, 0.0, 0.62)
add_box(0.62, 1.30, 0.035, 0.0, 0.0, 0.18)
for dx in (-0.30, 0.30):
    for dy in (-0.62, 0.62):
        add_box(0.065, 0.065, 0.62, dx, dy, 0.31)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="counter_shop",
        materials=[{"name": "tp_counter_wood", "rgba": [0.35, 0.22, 0.12, 1.0], "roughness": 0.72}],
        donor_map={"tp_counter_wood": ["/res/Stage/R_SP109/R03_00.arc", "model.bmd", "H_wood"]},
        size_units=145,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
