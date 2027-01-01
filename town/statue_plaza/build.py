from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# 100% Pure-Python detailed carved-stone Miku-inspired Hyrule Heroine plaza statue (2.85m tall):
# ornate stepped octagonal stone plinth with inscribed bronze plaque, slender stylized heroine in contrapposto stance
# with thigh-high boots, 12-pleat flared skirt, collared tunic & sculpted necktie, flared forearm sleeves,
# sculpted face & bangs, iconic twin hair-ties & sweeping S-curved twin-tails, and a sculpted right hand gripping a winged broadsword!

# 1. Ornate stepped octagonal stone plinth (z = 0..0.96) + framed bronze inscription plaque flush on front flat face (-Y = -0.452)
add_lathe(bm, uv_layer, [
    (0.002, 0.00), (0.74, 0.00), (0.72, 0.14), (0.60, 0.20),
    (0.52, 0.26), (0.49, 0.82), (0.60, 0.89), (0.60, 0.96), (0.002, 0.96),
], segs=8, mat_idx=0)
add_box(bm, uv_layer, (0.34, 0.030, 0.24), (0.0, -0.515, 0.54), mat_idx=1, bevel=0.005, uv_scale=3.0)
for rz in (0.59, 0.54, 0.49):
    add_box(bm, uv_layer, (0.24, 0.008, 0.012), (0.0, -0.532, rz), mat_idx=2, uv_scale=4.0)

# 2. Dynamic heroic stride legs & detailed sculpted heeled boots with ankle straps & buckles (z = 0.96..1.72)
# Both hips centered in pelvis (hy_hip = 0.0) so upper thighs stay cleanly inside the flared skirt;
# Right leg (-X): stepped forward (-Y = -0.14) with bent knee; Left leg (+X): trailing back (+Y = +0.10)
leg_specs = [
    (-0.095, -0.14, -0.11, -0.015, -0.03),  # front striding right leg
    ( 0.095,  0.10,  0.06,  0.015,  0.02),  # trailing back left leg
]
for sx, fy, ky, hy_hip, toe_yaw in leg_specs:
    # Multi-part detailed heeled boot: arched sole, stacked heel, sculpted instep vamp, toe cap, ankle strap & golden buckle
    add_box(bm, uv_layer, (0.068, 0.165, 0.018), (sx, fy - 0.015, 0.969), mat_idx=2, bevel=0.005, uv_scale=3.0)  # flat sole
    add_box(bm, uv_layer, (0.056, 0.048, 0.042), (sx, fy + 0.048, 0.992), mat_idx=2, bevel=0.005, uv_scale=3.0)  # stacked heel
    add_tube(bm, uv_layer, [(sx, fy + 0.025, 1.015), (sx, fy - 0.035, 1.005), (sx, fy - 0.090, 0.985)], [(0.030, 0.035), (0.026, 0.036), (0.014, 0.028)], segs=10, samples=4, mat_idx=2)  # instep & toe vamp
    add_tube(bm, uv_layer, [(sx, fy + 0.025, 1.045), (sx, fy + 0.025, 1.062)], 0.040, segs=10, samples=2, mat_idx=1)  # golden ankle strap
    # Sculpted boot shaft: ankle -> calf -> knee -> boot top (just below skirt hem at z = 1.44)
    cuff_y = ky * 0.80 + hy_hip * 0.20
    add_tube(bm, uv_layer, [
        (sx, fy + 0.025, 1.02), (sx, fy * 0.85 + ky * 0.15, 1.18),
        (sx * 0.98, ky, 1.35), (sx * 0.94, cuff_y, 1.44),
    ], [0.033, 0.046, 0.046, 0.050], segs=12, samples=8, mat_idx=2)
    add_sphere(bm, uv_layer, (sx * 0.98, ky - 0.028, 1.35), 0.024, segs=8, rings=5, scale=(1.0, 0.7, 1.1), mat_idx=2)  # kneecap
    add_tube(bm, uv_layer, [(sx * 0.94, cuff_y, 1.415), (sx * 0.93, cuff_y * 0.92, 1.445)], 0.054, segs=12, samples=2, mat_idx=1)  # boot cuff cleanly below skirt hem
    add_tube(bm, uv_layer, [(sx * 0.93, cuff_y * 0.92, 1.43), (sx * 0.82, hy_hip, 1.68)], [0.049, 0.056], segs=12, samples=4, mat_idx=0)  # upper thigh inside skirt

# 3. 12-pleat flared skirt (z = 1.46..1.75) generously clearing both striding thighs
n_pleats = 12
r_top_x, r_top_y = 0.132, 0.112
r_bot_x, r_bot_y = 0.255, 0.235
ring_t, ring_b = [], []
for i in range(n_pleats * 2):
    a = 2.0 * math.pi * i / (n_pleats * 2)
    pleat = 1.0 + (0.07 if i % 2 == 0 else -0.05)
    ring_t.append(bm.verts.new((math.cos(a) * r_top_x, math.sin(a) * r_top_y, 1.75)))
    ring_b.append(bm.verts.new((math.cos(a) * r_bot_x * pleat, math.sin(a) * r_bot_y * pleat, 1.46)))
connect_rings(bm, uv_layer, [ring_b, ring_t], 2)
cap_ring(bm, uv_layer, ring_b, 2, flip=True)
# Waistband
add_lathe(bm, uv_layer, [(0.135, 1.73), (0.135, 1.78)], segs=16, mat_idx=1, scale_y=0.82, cap_bot=False, cap_top=False)

# 4. Slender sculpted sleeveless collared tunic torso & flowing necktie (z = 1.76..2.22)
torso_prof = [
    (0.122, 1.76), (0.112, 1.88), (0.138, 2.02), (0.145, 2.13), (0.120, 2.19), (0.048, 2.24),
]
add_lathe(bm, uv_layer, torso_prof, segs=16, mat_idx=0, scale_y=0.72)
# Sculpted collar & long necktie hanging down the front (-Y)
add_lathe(bm, uv_layer, [(0.068, 2.16), (0.095, 2.20), (0.055, 2.23)], segs=12, mat_idx=2, scale_y=0.80, cap_bot=False, cap_top=False)
add_tube(bm, uv_layer, [(0.0, -0.095, 2.18), (0.0, -0.112, 2.02), (0.0, -0.105, 1.82), (0.0, -0.110, 1.74)], [(0.008, 0.018), (0.008, 0.022), (0.007, 0.028), (0.004, 0.006)], segs=6, samples=4, mat_idx=1)

# 5. Sculpted head, face, front bangs, twin hair-tie ribbons & dramatic long sweeping twin-tails!
add_tube(bm, uv_layer, [(0.0, 0.0, 2.22), (0.0, 0.0, 2.31)], 0.038, segs=10, samples=2, mat_idx=0)
# Head & jawline
add_sphere(bm, uv_layer, (0.0, -0.01, 2.41), 0.104, segs=16, rings=10, scale=(0.90, 0.98, 1.10), mat_idx=0)
add_sphere(bm, uv_layer, (0.0, -0.102, 2.40), 0.014, segs=6, rings=4, scale=(0.7, 1.0, 1.0), mat_idx=0)  # delicate nose
# Crown of hair & multi-layered sculpted front bangs (7 staggered strands) framing the face
add_sphere(bm, uv_layer, (0.0, 0.018, 2.438), 0.116, segs=16, rings=9, scale=(0.98, 1.05, 1.08), mat_idx=2)
for bx, bz, blen in (
    (-0.072, 2.49, 0.105), (-0.048, 2.50, 0.092), (-0.024, 2.505, 0.085),
    ( 0.000, 2.508, 0.095), ( 0.024, 2.505, 0.084), ( 0.048, 2.50, 0.092), ( 0.072, 2.49, 0.105),
):
    add_tube(bm, uv_layer, [(bx * 0.90, -0.075, bz), (bx * 1.04, -0.108, bz - blen * 0.55), (bx * 1.06, -0.104, bz - blen)], [0.016, 0.012, 0.003], segs=5, samples=4, mat_idx=2)

# Layered cheek-framing side locks, detailed hair-tie cuffs & multi-strand sweeping S-curved twin-tails!
for sx in (-1.0, 1.0):
    # Inner & outer cheek-framing locks
    add_tube(bm, uv_layer, [(sx * 0.086, -0.032, 2.45), (sx * 0.104, -0.048, 2.31), (sx * 0.092, -0.028, 2.16)], [0.020, 0.016, 0.005], segs=6, samples=5, mat_idx=2)
    add_tube(bm, uv_layer, [(sx * 0.098, -0.005, 2.44), (sx * 0.116, -0.015, 2.28), (sx * 0.108,  0.005, 2.12)], [0.018, 0.014, 0.004], segs=6, samples=5, mat_idx=2)
    # Detailed double-frame golden hair-tie cuff
    add_box(bm, uv_layer, (0.048, 0.048, 0.060), (sx * 0.118, 0.040, 2.48), mat_idx=1, bevel=0.006, uv_scale=4.0)
    add_box(bm, uv_layer, (0.056, 0.056, 0.016), (sx * 0.118, 0.040, 2.505), mat_idx=2, uv_scale=4.0)
    add_box(bm, uv_layer, (0.056, 0.056, 0.016), (sx * 0.118, 0.040, 2.455), mat_idx=2, uv_scale=4.0)
    # Main sweeping twin-tail core strand
    tail_main = [
        (sx * 0.125,  0.045, 2.48), (sx * 0.245,  0.085, 2.36), (sx * 0.345,  0.110, 2.04),
        (sx * 0.385,  0.090, 1.66), (sx * 0.445,  0.130, 1.32), (sx * 0.465,  0.160, 1.16),
    ]
    add_tube(bm, uv_layer, tail_main, [0.036, 0.048, 0.056, 0.048, 0.028, 0.006], segs=9, samples=12, mat_idx=2)
    # 2 secondary flowing outer & inner hair ribbons layered around each twin-tail for rich sculptural volume!
    tail_out = [
        (sx * 0.130,  0.030, 2.49), (sx * 0.275,  0.055, 2.34), (sx * 0.390,  0.070, 1.98),
        (sx * 0.430,  0.055, 1.58), (sx * 0.495,  0.095, 1.26),
    ]
    add_tube(bm, uv_layer, tail_out, [0.022, 0.028, 0.030, 0.022, 0.005], segs=7, samples=10, mat_idx=2)
    tail_in = [
        (sx * 0.120,  0.062, 2.47), (sx * 0.215,  0.115, 2.34), (sx * 0.305,  0.148, 2.00),
        (sx * 0.345,  0.135, 1.62), (sx * 0.395,  0.175, 1.30),
    ]
    add_tube(bm, uv_layer, tail_in, [0.022, 0.026, 0.028, 0.020, 0.005], segs=7, samples=10, mat_idx=2)

# 6. Left arm (+X) swept dynamically outward & back for heroic balance with seamless shoulder, flared sleeve & open sculpted hand
add_sphere(bm, uv_layer, (0.138, 0.0, 2.135), 0.044, segs=10, rings=6, scale=(1.05, 0.92, 1.0), mat_idx=0)  # sculpted deltoid
add_tube(bm, uv_layer, [(0.100, 0.0, 2.135), (0.175, 0.025, 2.085), (0.25, 0.07, 1.98), (0.34, 0.14, 1.84)], [0.038, 0.035, 0.030, 0.024], segs=10, samples=10, mat_idx=0)
add_tube(bm, uv_layer, [(0.235, 0.060, 2.00), (0.285, 0.098, 1.925), (0.33, 0.135, 1.85)], [0.034, 0.042, 0.052], segs=10, samples=6, mat_idx=2)
add_sphere(bm, uv_layer, (0.355, 0.150, 1.82), 0.024, segs=8, rings=5, scale=(0.85, 1.0, 1.15), mat_idx=0)
for fi in range(4):
    fy = 0.136 + fi * 0.010
    add_tube(bm, uv_layer, [(0.360, fy, 1.805), (0.382, fy + 0.012, 1.772)], [0.0055, 0.0038], segs=5, samples=2, mat_idx=0)
add_tube(bm, uv_layer, [(0.348, 0.132, 1.822), (0.355, 0.112, 1.802)], [0.006, 0.004], segs=5, samples=2, mat_idx=0)

# 7. Right arm (-X) raised high & boldly forward with seamless shoulder, flared sleeve & DETAILED SCULPTED FIST gripping the sword hilt!
hx, hy, hz = -0.22, -0.35, 2.24
add_sphere(bm, uv_layer, (-0.138, 0.0, 2.135), 0.044, segs=10, rings=6, scale=(1.05, 0.92, 1.0), mat_idx=0)  # sculpted deltoid
add_tube(bm, uv_layer, [(-0.100, 0.0, 2.135), (-0.185, -0.075, 2.105), (-0.24, -0.16, 2.08), (hx, hy + 0.015, hz)], [0.038, 0.035, 0.030, 0.024], segs=10, samples=10, mat_idx=0)
add_tube(bm, uv_layer, [(-0.23, -0.145, 2.085), (-0.225, -0.235, 2.150), (hx + 0.01, hy + 0.035, hz - 0.02)], [0.034, 0.042, 0.052], segs=10, samples=6, mat_idx=2)
# Sculpted wrist, palm & knuckle ridge on the outer/back side of the hilt
add_sphere(bm, uv_layer, (hx - 0.014, hy + 0.012, hz), 0.026, segs=10, rings=6, scale=(0.82, 1.05, 1.38), mat_idx=0)
# 4 articulated multi-jointed curled fingers + knuckle bumps wrapping tightly around the front (-Y) of the golden hilt!
for fi in range(4):
    fz = hz - 0.030 + fi * 0.020
    add_sphere(bm, uv_layer, (hx - 0.024, hy - 0.014, fz), 0.0085, segs=6, rings=4, mat_idx=0)  # knuckle
    f_pts = [
        (hx - 0.016, hy + 0.008, fz),
        (hx - 0.025, hy - 0.016, fz),
        (hx - 0.004, hy - 0.028, fz),
        (hx + 0.018, hy - 0.020, fz),
        (hx + 0.022, hy - 0.004, fz),
    ]
    add_tube(bm, uv_layer, f_pts, [0.0078, 0.0074, 0.0068, 0.0058, 0.0046], segs=6, samples=7, mat_idx=0)
# Articulated opposing thumb curling over the top of the index/middle fingers
th_pts = [(hx + 0.008, hy + 0.014, hz + 0.026), (hx + 0.025, hy - 0.004, hz + 0.034), (hx + 0.014, hy - 0.026, hz + 0.028), (hx - 0.004, hy - 0.030, hz + 0.022)]
add_tube(bm, uv_layer, th_pts, [0.0090, 0.0080, 0.0068, 0.0052], segs=6, samples=6, mat_idx=0)

# 8. Detailed winged golden-hilted Hyrule broadsword passing squarely through her closed right fist!
add_tube(bm, uv_layer, [(hx, hy + 0.03, hz - 0.11), (hx, hy - 0.03, hz + 0.11)], 0.016, segs=8, samples=2, mat_idx=1)
add_sphere(bm, uv_layer, (hx, hy + 0.035, hz - 0.125), 0.026, segs=8, rings=5, mat_idx=1)
gx, gy, gz = hx, hy - 0.03, hz + 0.11
add_tube(bm, uv_layer, [(gx - 0.14, gy - 0.01, gz + 0.03), (gx, gy, gz), (gx + 0.14, gy - 0.01, gz + 0.03)], [0.012, 0.022, 0.012], segs=6, samples=5, mat_idx=1)
add_tube(bm, uv_layer, [(gx, gy, gz), (gx, gy - 0.18, gz + 0.66), (gx, gy - 0.21, gz + 0.78)], [(0.012, 0.038), (0.010, 0.030), (0.002, 0.003)], segs=6, samples=3, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="statue_plaza",
        materials=[
            {"name": "tp_stat_stone", "rgba": [0.46, 0.45, 0.43, 1.0], "roughness": 0.86},
            {"name": "tp_stat_gold",  "rgba": [0.78, 0.62, 0.22, 1.0], "roughness": 0.30, "metallic": 0.88},
            {"name": "tp_stat_dark",  "rgba": [0.36, 0.36, 0.37, 1.0], "roughness": 0.88, "tint": [0.76, 0.76, 0.78]},
        ],
        donor_map={
            "tp_stat_stone": "stone_dark",
            "tp_stat_gold":  "gold_ornate",
            "tp_stat_dark":  "stone_dark",
        },
        size_units=295,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
