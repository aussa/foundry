from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Hyrule Castle Town wooden canopy merchant stall (2.20w x 1.25d x 2.35h):
# 4 sturdy timber posts, front display counter with lower storage shelf, and a sloped alternating crimson/cream striped cloth canopy
# 1. 4 vertical corner timber posts (front taller z=2.25, rear z=1.95 for sloped canopy)
for sx in (-1.04, 1.04):
    add_box(bm, uv_layer, (0.09, 0.09, 2.25), (sx, -0.56, 1.125), mat_idx=0, uv_scale=1.5)
    add_box(bm, uv_layer, (0.09, 0.09, 1.95), (sx,  0.56, 0.975), mat_idx=0, uv_scale=1.5)
    # Side roof rafters connecting front & rear posts
    add_tube(bm, uv_layer, [(sx, -0.66, 2.28), (sx, 0.66, 1.92)], 0.042, segs=6, samples=2, mat_idx=0)
# Top front & back crossbeams
add_box(bm, uv_layer, (2.20, 0.08, 0.08), (0.0, -0.56, 2.22), mat_idx=0, uv_scale=1.5)
add_box(bm, uv_layer, (2.20, 0.08, 0.08), (0.0,  0.56, 1.92), mat_idx=0, uv_scale=1.5)

# 2. Front merchant counter (z = 0.0..0.88) with enclosed wooden front panel & wide plank counter top
add_box(bm, uv_layer, (2.16, 0.62, 0.06), (0.0, -0.32, 0.88), mat_idx=1, bevel=0.008, uv_scale=1.5)
add_box(bm, uv_layer, (2.04, 0.05, 0.82), (0.0, -0.56, 0.44), mat_idx=0, uv_scale=1.5)
add_box(bm, uv_layer, (2.04, 0.50, 0.04), (0.0, -0.30, 0.32), mat_idx=1, uv_scale=1.5)

# 3. Sloped alternating crimson & cream striped fabric canopy (7 stripes across X) + hanging front valance flaps
ang = math.atan2(-0.34, 1.32)
ca, sa = math.cos(ang), math.sin(ang)
n_st = 7
sw = 2.28 / n_st
for i in range(n_st):
    sx = -1.14 + (i + 0.5) * sw
    cmat = 2 if i % 2 == 0 else 3
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        px = v.co.x * (sw + 0.002) + sx
        py = v.co.y * 1.44
        pz = v.co.z * 0.024
        v.co = Vector((px, py * ca - pz * sa, py * sa + pz * ca + 2.13))
    for f in list({f for v in verts for f in v.link_faces}):
        f.material_index = cmat
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.y * 2.0)
    # Hanging front valance flap
    add_box(bm, uv_layer, (sw - 0.01, 0.018, 0.22), (sx, -0.69, 2.20), mat_idx=cmat, uv_scale=2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="market_stall",
        materials=[
            {"name": "tp_mst_dark",  "rgba": [0.34, 0.21, 0.12, 1.0], "roughness": 0.80},
            {"name": "tp_mst_plank", "rgba": [0.48, 0.32, 0.18, 1.0], "roughness": 0.78},
            {"name": "tp_mst_red",   "rgba": [0.64, 0.16, 0.16, 1.0], "roughness": 0.88, "tint": [0.76, 0.20, 0.20]},
            {"name": "tp_mst_cream", "rgba": [0.88, 0.82, 0.68, 1.0], "roughness": 0.88, "tint": [0.94, 0.88, 0.74]},
        ],
        donor_map={
            "tp_mst_dark":  "wood_dark",
            "tp_mst_plank": "wood_plank",
            "tp_mst_red":   "ceramic_cream",
            "tp_mst_cream": "ceramic_cream",
        },
        size_units=235,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
