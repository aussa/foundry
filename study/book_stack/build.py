from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Neat stack of 4 hardcover books with varied sizes, slight natural yaw offsets, spine ribs, and dense page lines
books = [
    # (w, d, h, yaw_deg, cover_mat)
    (0.220, 0.290, 0.044,   0.0, 0),
    (0.200, 0.268, 0.038,   8.5, 1),
    (0.188, 0.252, 0.040,  -6.0, 2),
    (0.172, 0.232, 0.034,  11.0, 0),
]

z_cur = 0.0
for bw, bd, bh, yaw_deg, cmat in books:
    yaw = math.radians(yaw_deg)
    ca, sa = math.cos(yaw), math.sin(yaw)

    def add_rot_box(size, local_pos, mat_idx):
        lx, ly, lz = local_pos
        wx = lx * ca - ly * sa
        wy = lx * sa + ly * ca
        ret = bmesh.ops.create_cube(bm, size=1.0)
        verts = ret["verts"]
        for v in verts:
            px = v.co.x * size[0]
            py = v.co.y * size[1]
            pz = v.co.z * size[2]
            v.co = Vector((px * ca - py * sa + wx, px * sa + py * ca + wy, pz + lz))
        faces = list({f for v in verts for f in v.link_faces})
        for f in faces:
            f.material_index = mat_idx
            for loop in f.loops:
                loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.y * 3.0 + loop.vert.co.z * 3.0)

    # Bottom cover, top cover, spine
    add_rot_box((bw, bd, 0.005), (0.0, 0.0, z_cur + 0.0025), cmat)
    add_rot_box((bw, bd, 0.005), (0.0, 0.0, z_cur + bh - 0.0025), cmat)
    add_rot_box((0.008, bd, bh), (-bw * 0.5 + 0.004, 0.0, z_cur + bh * 0.5), cmat)
    # Spine raised bands
    for sy in (-bd * 0.30, 0.0, bd * 0.30):
        add_rot_box((0.011, 0.010, bh + 0.002), (-bw * 0.5 + 0.003, sy, z_cur + bh * 0.5), 4)
    # Page block
    pb_h = bh - 0.010
    add_rot_box((bw - 0.014, bd - 0.014, pb_h), (0.003, 0.0, z_cur + bh * 0.5), 3)
    # Dense darker page-edge lines
    n_lines = 7
    for k in range(1, n_lines):
        zl = z_cur + 0.005 + pb_h * (k / float(n_lines))
        add_rot_box((bw - 0.012, bd - 0.012, 0.0008), (0.0035, 0.0, zl), 5)

    z_cur += bh
'''


def build():
    build_asset(
        out_dir=HERE,
        name="book_stack",
        materials=[
            {"name": "tp_bstk_red",   "rgba": [0.42, 0.14, 0.12, 1.0], "roughness": 0.72, "tint": [0.55, 0.20, 0.18]},
            {"name": "tp_bstk_green", "rgba": [0.16, 0.30, 0.18, 1.0], "roughness": 0.74, "tint": [0.22, 0.42, 0.25]},
            {"name": "tp_bstk_navy",  "rgba": [0.14, 0.20, 0.36, 1.0], "roughness": 0.72, "tint": [0.20, 0.28, 0.48]},
            {"name": "tp_bstk_page",  "rgba": [0.84, 0.78, 0.66, 1.0], "roughness": 0.86, "tint": [0.92, 0.87, 0.75]},
            {"name": "tp_bstk_gold",  "rgba": [0.76, 0.60, 0.24, 1.0], "roughness": 0.35, "metallic": 0.80},
            {"name": "tp_bstk_lines", "rgba": [0.56, 0.50, 0.40, 1.0], "roughness": 0.88, "tint": [0.64, 0.58, 0.46]},
        ],
        donor_map={
            "tp_bstk_red":   "wood_dark",
            "tp_bstk_green": "wood_dark",
            "tp_bstk_navy":  "wood_dark",
            "tp_bstk_page":  "ceramic_cream",
            "tp_bstk_gold":  "gold_band",
            "tp_bstk_lines": "ceramic_cream",
        },
        size_units=29,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
