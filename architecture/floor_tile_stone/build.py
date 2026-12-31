from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
def add_stone(sx, sy, sz, cx, cy, cz, mat_idx):
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        v.co.x = v.co.x * sx + cx
        v.co.y = v.co.y * sy + cy
        v.co.z = v.co.z * sz + cz
    edges = [e for e in bm.edges if all(v in verts for v in e.verts)]
    res = bmesh.ops.bevel(bm, geom=edges, offset=0.012, segments=1, affect="EDGES")
    all_verts = set(verts) | set(res["verts"])
    for f in bm.faces:
        if all(v in all_verts for v in f.verts):
            f.material_index = mat_idx
            for lp in f.loops:
                p = lp.vert.co
                lp[uv_layer].uv = (p.x * 0.7, p.y * 0.7)

add_stone(2.0, 2.0, 0.04, 0.0, 0.0, 0.02, 1)
for r in range(4):
    for c in range(4):
        x = -0.75 + c * 0.50 + (0.12 if r % 2 else -0.12)
        y = -0.75 + r * 0.50
        add_stone(0.44, 0.44, 0.032, x, y, 0.045, 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="floor_tile_stone",
        materials=[
            {"name": "tp_floor_cobble", "rgba": [0.42, 0.39, 0.35, 1.0], "roughness": 0.76},
            {"name": "tp_floor_mortar", "rgba": [0.18, 0.17, 0.16, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_floor_cobble": ["/res/Object/Lv9_mvkai.arc", "lv9_moobkai.bmd", "Q_RengaWallWT"],
            "tp_floor_mortar": ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
        },
        size_units=200,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
