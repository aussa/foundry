from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed genuinely-hollow domed brick pottery kiln with an open arched doorway into the dark interior firing chamber,
# 3 hollow terracotta clay pots resting inside on the stone hearth floor, 2 forged iron tension bands, and a hollow corbelled chimney!
# 1. Stepped stone plinth & firing floor (z = 0..0.34)
add_lathe(bm, uv_layer, [(0.002, 0.0), (0.68, 0.0), (0.68, 0.10), (0.64, 0.12), (0.62, 0.34), (0.002, 0.34)], segs=18, mat_idx=0)

# 2. Genuinely hollow brick dome (z = 0.34..1.24) with an open arched doorway on the front (-Y, angle ~ -90 deg)!
dome_levels = [
    (0.58, 0.34),
    (0.57, 0.56),
    (0.53, 0.78),
    (0.44, 0.96),
    (0.30, 1.12),
    (0.16, 1.24),
]
segs = 18
wall_t = 0.055
outer_rings = []
inner_rings = []
for r, z in dome_levels:
    o_r, i_r = [], []
    for k in range(segs):
        # Start at -90 deg (-Y front) so k=0 is dead-center front, and k=17, 0, 1 are the doorway!
        a = -0.5 * math.pi + 2.0 * math.pi * k / segs
        ca, sa = math.cos(a), math.sin(a)
        o_r.append(bm.verts.new((ca * r, sa * r, z)))
        i_r.append(bm.verts.new((ca * max(0.08, r - wall_t), sa * max(0.08, r - wall_t), z)))
    outer_rings.append(o_r)
    inner_rings.append(i_r)

def make_q(v0, v1, v2, v3, mat):
    f = bm.faces.new((v0, v1, v2, v3))
    f.material_index = mat
    for loop in f.loops:
        loop[uv_layer].uv = (loop.vert.co.x * 2.0, loop.vert.co.z * 2.0)

# Doorway cutout: omit segments k in {0, 17} for lower 2 bands (z = 0.34..0.78) to create a wide open doorway!
for lv in range(len(dome_levels) - 1):
    for k in range(segs):
        kn = (k + 1) % segs
        is_door = (lv < 2) and (k in (0, segs - 1))
        if is_door:
            continue
        # Outer brick wall
        make_q(outer_rings[lv][k], outer_rings[lv][kn], outer_rings[lv+1][kn], outer_rings[lv+1][k], 1)
        # Inner dark soot-stained brick wall
        make_q(inner_rings[lv][kn], inner_rings[lv][k], inner_rings[lv+1][k], inner_rings[lv+1][kn], 2)

# Seal the exposed doorway jambs & lintel thickness
for lv in range(2):
    # Right jamb (k = 1)
    make_q(inner_rings[lv][1], outer_rings[lv][1], outer_rings[lv+1][1], inner_rings[lv+1][1], 1)
    # Left jamb (k = segs - 1)
    make_q(outer_rings[lv][segs-1], inner_rings[lv][segs-1], inner_rings[lv+1][segs-1], outer_rings[lv+1][segs-1], 1)
for k in (0, segs - 1):
    kn = (k + 1) % segs
    make_q(outer_rings[2][k], outer_rings[2][kn], inner_rings[2][kn], inner_rings[2][k], 1)

# 3. Hollow corbelled brick chimney flue on top (z = 1.20..1.58)
chimney_prof = [(0.16, 1.20), (0.16, 1.48), (0.21, 1.52), (0.21, 1.58)]
add_hollow_lathe(bm, uv_layer, chimney_prof, wall_thickness=0.042, floor_z=1.22, segs=16, mat_idx=1)

# 4. 2 forged iron tension bands wrapping around the dome (upper full ring, lower horseshoe ending at doorway jambs)
pts_up = [(math.cos(2 * math.pi * i / 18) * 0.515, math.sin(2 * math.pi * i / 18) * 0.515, 0.82) for i in range(19)]
add_tube(bm, uv_layer, pts_up, 0.014, segs=6, samples=18, mat_idx=3, cap_start=False, cap_end=False)
pts_lo = [(-math.sin(a) * 0.582, math.cos(a) * 0.582, 0.50) for a in [math.radians(-155 + 310 * i / 16) for i in range(17)]]
add_tube(bm, uv_layer, pts_lo, 0.014, segs=6, samples=17, mat_idx=3)

# 5. Projecting stone arch framing the open doorway (-Y) + hearth apron ledge
for sx in (-0.23, 0.23):
    add_box(bm, uv_layer, (0.09, 0.20, 0.44), (sx, -0.58, 0.56), mat_idx=0, uv_scale=2.0)
add_box(bm, uv_layer, (0.58, 0.20, 0.05), (0.0, -0.66, 0.34), mat_idx=0, uv_scale=2.0)
add_tube(bm, uv_layer, [(-0.24, -0.59, 0.76), (-0.15, -0.59, 0.88), (0.0, -0.59, 0.92), (0.15, -0.59, 0.88), (0.24, -0.59, 0.76)], 0.048, segs=6, samples=9, mat_idx=0)
add_box(bm, uv_layer, (0.09, 0.12, 0.11), (0.0, -0.61, 0.93), mat_idx=0, uv_scale=3.0)

# Side iron inspection vent door (+X)
add_box(bm, uv_layer, (0.04, 0.18, 0.20), (0.53, 0.0, 0.74), mat_idx=3, uv_scale=3.0)
add_tube(bm, uv_layer, [(0.56, -0.05, 0.74), (0.56, 0.05, 0.74)], 0.010, segs=6, samples=2, mat_idx=3)

# 6. 3 hollow terracotta clay pots resting INSIDE the hollow kiln on the stone firing floor (z = 0.34), clearly visible through the open doorway!
pot_tall = [(0.052, 0.0), (0.092, 0.09), (0.088, 0.20), (0.048, 0.27), (0.060, 0.31)]
pot_med  = [(0.045, 0.0), (0.078, 0.07), (0.074, 0.15), (0.042, 0.21), (0.052, 0.24)]
pot_sm   = [(0.038, 0.0), (0.066, 0.05), (0.062, 0.12), (0.036, 0.16), (0.044, 0.19)]
add_hollow_lathe(bm, uv_layer, pot_tall, wall_thickness=0.010, floor_z=0.014, segs=12, mat_idx=4, center=(-0.09, -0.10, 0.34))
add_hollow_lathe(bm, uv_layer, pot_med,  wall_thickness=0.009, floor_z=0.012, segs=12, mat_idx=4, center=( 0.11, -0.14, 0.34))
add_hollow_lathe(bm, uv_layer, pot_sm,   wall_thickness=0.008, floor_z=0.010, segs=12, mat_idx=4, center=( 0.01, -0.28, 0.34))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="kiln",
        materials=[
            {"name": "tp_kiln_stone", "rgba": [0.40, 0.38, 0.36, 1.0], "roughness": 0.90},
            {"name": "tp_kiln_brick", "rgba": [0.56, 0.30, 0.20, 1.0], "roughness": 0.88, "tint": [0.72, 0.40, 0.28]},
            {"name": "tp_kiln_soot",  "rgba": [0.16, 0.13, 0.12, 1.0], "roughness": 0.95, "tint": [0.22, 0.18, 0.16]},
            {"name": "tp_kiln_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.86},
            {"name": "tp_kiln_clay",  "rgba": [0.68, 0.42, 0.26, 1.0], "roughness": 0.76, "tint": [0.78, 0.50, 0.32]},
        ],
        donor_map={
            "tp_kiln_stone": "stone_dark",
            "tp_kiln_brick": "stone_dark",
            "tp_kiln_soot":  "stone_dark",
            "tp_kiln_iron":  "iron_forged",
            "tp_kiln_clay":  "ceramic_cream",
        },
        size_units=160,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
