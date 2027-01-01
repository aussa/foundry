from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed organic bear/wolf fur floor pelt rug: single continuous contoured hide silhouette (broad shoulders, pinched waist,
# 4 organic splayed curved paws with claws, ruffed fur edge, darker dorsal spine & shoulder saddle, bushy tail, and detailed 3D bear head)
# 1. Continuous 48-point contoured pelt polygon (2 concentric rings: outer fur rim + inner raised spine ridge)
outline = [
    # Start at front neck (+Y) and go counter-clockwise around the organic bear pelt silhouette
    ( 0.00,  0.66), ( 0.16,  0.62), ( 0.28,  0.54),
    # Front-right leg & rounded paw
    ( 0.44,  0.68), ( 0.62,  0.76), ( 0.72,  0.70), ( 0.70,  0.56), ( 0.54,  0.42),
    # Right torso flank (pinched waist)
    ( 0.44,  0.22), ( 0.40,  0.00), ( 0.44, -0.22),
    # Back-right leg & rounded paw
    ( 0.56, -0.44), ( 0.68, -0.64), ( 0.64, -0.78), ( 0.48, -0.78), ( 0.34, -0.58),
    # Rear & tail base
    ( 0.16, -0.62), ( 0.00, -0.66), (-0.16, -0.62),
    # Back-left leg & rounded paw
    (-0.34, -0.58), (-0.48, -0.78), (-0.64, -0.78), (-0.68, -0.64), (-0.56, -0.44),
    # Left torso flank
    (-0.44, -0.22), (-0.40,  0.00), (-0.44,  0.22),
    # Front-left leg & rounded paw
    (-0.54,  0.42), (-0.70,  0.56), (-0.72,  0.70), (-0.62,  0.76), (-0.44,  0.68),
    (-0.28,  0.54), (-0.16,  0.62),
]
n_p = len(outline)
bot_o = [bm.verts.new((x, y, 0.0)) for (x, y) in outline]
top_o = [bm.verts.new((x, y, 0.014 + 0.004 * math.sin(i * 1.7))) for i, (x, y) in enumerate(outline)]
top_m = [bm.verts.new((x * 0.55, y * 0.60, 0.024)) for (x, y) in outline]
c_bot = bm.verts.new((0.0, 0.0, 0.0))
c_top = bm.verts.new((0.0, 0.0, 0.028))

for i in range(n_p):
    j = (i + 1) % n_p
    # Outer fur border (warm brown)
    f_outer = bm.faces.new((top_m[i], top_o[i], top_o[j], top_m[j]))
    f_outer.material_index = 0
    # Inner darker dorsal fur saddle
    f_inner = bm.faces.new((c_top, top_m[i], top_m[j]))
    f_inner.material_index = 1
    # Side bevel & bottom
    f_side = bm.faces.new((bot_o[i], bot_o[j], top_o[j], top_o[i]))
    f_side.material_index = 1
    f_bot = bm.faces.new((c_bot, bot_o[j], bot_o[i]))
    f_bot.material_index = 1
    for f in (f_outer, f_inner, f_side, f_bot):
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 1.6, loop.vert.co.y * 1.6)

# 2. 4 curved claws at each of the 4 rounded paws
paws = [
    ( 0.66,  0.69,  0.65,  0.75),
    (-0.66,  0.69, -0.65,  0.75),
    ( 0.60, -0.74,  0.55, -0.83),
    (-0.60, -0.74, -0.55, -0.83),
]
for px, py, dx, dy in paws:
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    sx, sy = -uy, ux
    for off in (-0.045, -0.015, 0.015, 0.045):
        cx, cy = px + sx * off, py + sy * off
        add_tube(bm, uv_layer, [(cx, cy, 0.010), (cx + ux * 0.048, cy + uy * 0.048, 0.004)], [0.008, 0.0025], segs=5, samples=2, mat_idx=2)

# 3. Low-profile tapered flat furry tail hugging the floor at the back (-Y)
add_tube(bm, uv_layer, [(0.0, -0.62, 0.013), (0.02, -0.78, 0.011), (0.04, -0.92, 0.007)], [(0.015, 0.046), (0.012, 0.034), (0.005, 0.012)], segs=8, samples=3, mat_idx=1)

# 4. Low-profile flattened bear head resting naturally on the floor at the front (+Y)
add_sphere(bm, uv_layer, (0.0, 0.72, 0.036), 0.155, segs=12, rings=6, scale=(1.08, 1.12, 0.26), mat_idx=1)
# Low cheek ruffs blending into the hide
for sx in (-0.125, 0.125):
    add_sphere(bm, uv_layer, (sx, 0.68, 0.024), 0.072, segs=8, rings=5, scale=(0.95, 1.05, 0.24), mat_idx=0)
# Flattened tapered snout + dark nose pad
add_tube(bm, uv_layer, [(0.0, 0.79, 0.030), (0.0, 0.94, 0.020)], [(0.028, 0.062), (0.016, 0.038)], segs=10, samples=2, mat_idx=0)
add_sphere(bm, uv_layer, (0.0, 0.955, 0.024), 0.022, segs=8, rings=5, scale=(1.15, 0.85, 0.65), mat_idx=2)
# 2 small low-profile bear ears
for sx in (-0.105, 0.105):
    add_sphere(bm, uv_layer, (sx, 0.67, 0.068), 0.034, segs=8, rings=5, scale=(0.90, 0.50, 0.75), mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="pelt_rug",
        materials=[
            {"name": "tp_pelt_fur",  "rgba": [0.46, 0.32, 0.20, 1.0], "roughness": 0.92, "tint": [0.58, 0.42, 0.28]},
            {"name": "tp_pelt_dark", "rgba": [0.26, 0.18, 0.12, 1.0], "roughness": 0.92, "tint": [0.34, 0.24, 0.16]},
            {"name": "tp_pelt_claw", "rgba": [0.14, 0.12, 0.10, 1.0], "roughness": 0.60, "tint": [0.18, 0.16, 0.14]},
        ],
        donor_map={
            "tp_pelt_fur":  "wood_plank",
            "tp_pelt_dark": "wood_dark",
            "tp_pelt_claw": "iron_forged",
        },
        size_units=198,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
