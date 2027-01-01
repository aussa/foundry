from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed stack of 4 neatly folded textiles: each folded cloth has 2 distinct stacked fabric halves
# with a visible fold crease, rounded folded spine on one side, woven gold/cream trim stripe, and natural yaw offsets
layers = [
    # (w, d, h, yaw_deg, mat_idx)
    (0.35, 0.27, 0.048,  0.0, 0),
    (0.33, 0.25, 0.044,  6.5, 1),
    (0.31, 0.24, 0.044, -5.0, 2),
    (0.29, 0.22, 0.042,  8.0, 3),
]

z_cur = 0.0
for idx, (lw, ld, lh, ydeg, mat) in enumerate(layers):
    yaw = math.radians(ydeg)
    ca, sa = math.cos(yaw), math.sin(yaw)

    def put_box(sx, sy, sz, lx, ly, lz, m_idx):
        ret = bmesh.ops.create_cube(bm, size=1.0)
        verts = ret["verts"]
        for v in verts:
            px = v.co.x * sx + lx
            py = v.co.y * sy + ly
            pz = v.co.z * sz + lz
            v.co = Vector((px * ca - py * sa, px * sa + py * ca, pz))
        faces = list({f for v in verts for f in v.link_faces})
        for f in faces:
            f.material_index = m_idx
            for loop in f.loops:
                loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.y * 3.0 + loop.vert.co.z * 3.0)

    # Lower & upper folded halves separated by a slight crease gap (realistic folded blanket look)
    half_h = lh * 0.44
    put_box(lw, ld - lh * 0.35, half_h, 0.0, 0.0, z_cur + half_h * 0.5, mat)
    put_box(lw * 0.99, ld - lh * 0.35, half_h, 0.0, 0.0, z_cur + lh - half_h * 0.5, mat)
    # Dark inner crease shadow band between the two folded halves
    put_box(lw * 0.97, ld - lh * 0.45, lh * 0.14, 0.0, 0.0, z_cur + lh * 0.5, 4)

    # Rounded folded spine along the front (-Y) edge connecting top & bottom halves
    ly = -(ld * 0.5 - lh * 0.22)
    p0 = (-lw * 0.5 * ca - ly * sa, -lw * 0.5 * sa + ly * ca, z_cur + lh * 0.5)
    p1 = ( lw * 0.5 * ca - ly * sa,  lw * 0.5 * sa + ly * ca, z_cur + lh * 0.5)
    add_tube(bm, uv_layer, [p0, p1], lh * 0.48, segs=10, samples=2, mat_idx=mat)

    # Woven decorative trim stripe near the edge of each textile
    put_box(lw + 0.002, 0.022, lh * 0.96, 0.0, ld * 0.26, z_cur + lh * 0.5, 5)

    z_cur += lh
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cloth_stack",
        materials=[
            {"name": "tp_cstk_navy",  "rgba": [0.16, 0.24, 0.44, 1.0], "roughness": 0.88, "tint": [0.22, 0.32, 0.58]},
            {"name": "tp_cstk_red",   "rgba": [0.58, 0.16, 0.16, 1.0], "roughness": 0.88, "tint": [0.72, 0.20, 0.20]},
            {"name": "tp_cstk_green", "rgba": [0.18, 0.38, 0.22, 1.0], "roughness": 0.88, "tint": [0.24, 0.48, 0.28]},
            {"name": "tp_cstk_ochre", "rgba": [0.74, 0.56, 0.22, 1.0], "roughness": 0.88, "tint": [0.86, 0.66, 0.28]},
            {"name": "tp_cstk_seam",  "rgba": [0.14, 0.12, 0.10, 1.0], "roughness": 0.95, "tint": [0.18, 0.16, 0.14]},
            {"name": "tp_cstk_gold",  "rgba": [0.82, 0.68, 0.30, 1.0], "roughness": 0.45, "metallic": 0.55},
        ],
        donor_map={
            "tp_cstk_navy":  "ceramic_cream",
            "tp_cstk_red":   "ceramic_cream",
            "tp_cstk_green": "ceramic_cream",
            "tp_cstk_ochre": "ceramic_cream",
            "tp_cstk_seam":  "ceramic_cream",
            "tp_cstk_gold":  "gold_band",
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
