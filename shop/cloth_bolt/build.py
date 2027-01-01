from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tightly spirally rolled tailor's fabric bolt with realistic subtle ~2.5mm air gaps between layers
# and a seamlessly connected unrolled tail continuing straight out from the bottom of the outer wrap!
hx = 0.24
thick = 0.0052
r_start = 0.012
r_gap = 0.0080  # tight realistic gap (~2.8mm air space between each fabric layer)
n_turns = 2.75  # ends at 270 deg (bottom of the roll, tangent pointing straight along -Y!)
n_steps = 48
r_end = r_start + r_gap * n_turns
zc = r_end + thick * 0.5  # bottom of outer wrap rests directly on z = 0!

pts_in_l, pts_out_l = [], []
pts_in_r, pts_out_r = [], []

# 1. Spiral roll from inner core to bottom tangent (theta = 0 .. 2.75 * 2pi)
for i in range(n_steps + 1):
    theta = (i / float(n_steps)) * (2.0 * math.pi * n_turns)
    r = r_start + r_gap * (theta / (2.0 * math.pi))
    cy = math.cos(theta) * r
    cz = zc + math.sin(theta) * r
    ny, nz = math.cos(theta), math.sin(theta)
    yi, zi = cy - ny * thick * 0.5, cz - nz * thick * 0.5
    yo, zo = cy + ny * thick * 0.5, cz + nz * thick * 0.5
    pts_in_l.append(bm.verts.new((-hx, yi, zi)))
    pts_out_l.append(bm.verts.new((-hx, yo, zo)))
    pts_in_r.append(bm.verts.new(( hx, yi, zi)))
    pts_out_r.append(bm.verts.new(( hx, yo, zo)))

# 2. Seamlessly extend the exact same cloth sheet straight out along +Y onto the table (y = 0 -> +0.16)
for s in range(1, 5):
    y_tail = 0.16 * (s / 4.0)
    zi = thick
    zo = 0.0
    pts_in_l.append(bm.verts.new((-hx, y_tail, zi)))
    pts_out_l.append(bm.verts.new((-hx, y_tail, zo)))
    pts_in_r.append(bm.verts.new(( hx, y_tail, zi)))
    pts_out_r.append(bm.verts.new(( hx, y_tail, zo)))

def make_q(v0, v1, v2, v3, mat=0):
    f = bm.faces.new((v3, v2, v1, v0))
    f.material_index = mat
    for loop in f.loops:
        loop[uv_layer].uv = (loop.vert.co.x * 3.0, loop.vert.co.y * 3.0 + loop.vert.co.z * 3.0)

total_seg = len(pts_in_l) - 1
for i in range(total_seg):
    make_q(pts_out_l[i], pts_out_r[i], pts_out_r[i+1], pts_out_l[i+1], 0)
    make_q(pts_in_r[i], pts_in_l[i], pts_in_l[i+1], pts_in_r[i+1], 1)
    make_q(pts_in_l[i], pts_out_l[i], pts_out_l[i+1], pts_in_l[i+1], 0)
    make_q(pts_out_r[i], pts_in_r[i], pts_in_r[i+1], pts_out_r[i+1], 0)

# Cap inner start and outer tail end
make_q(pts_in_l[0], pts_in_r[0], pts_out_r[0], pts_out_l[0], 0)
make_q(pts_out_l[-1], pts_out_r[-1], pts_in_r[-1], pts_in_l[-1], 0)

# Gold woven trim stripe along the loose tail edge
add_box(bm, uv_layer, (0.482, 0.014, 0.0062), (0.0, 0.145, 0.0031), mat_idx=2, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cloth_bolt",
        materials=[
            {"name": "tp_cbolt_cloth", "rgba": [0.58, 0.14, 0.16, 1.0], "roughness": 0.88, "tint": [0.72, 0.18, 0.20]},
            {"name": "tp_cbolt_inner", "rgba": [0.36, 0.08, 0.10, 1.0], "roughness": 0.92, "tint": [0.46, 0.11, 0.13]},
            {"name": "tp_cbolt_gold",  "rgba": [0.80, 0.64, 0.24, 1.0], "roughness": 0.42, "metallic": 0.65},
        ],
        donor_map={
            "tp_cbolt_cloth": "ceramic_cream",
            "tp_cbolt_inner": "ceramic_cream",
            "tp_cbolt_gold":  "gold_band",
        },
        size_units=50,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
