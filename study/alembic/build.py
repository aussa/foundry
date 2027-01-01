from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Copper & glass alchemy alembic still: copper tripod stand with brazier burner, round glass boiling flask with glowing emerald liquid, domed copper/glass alembic helm with curved swan-neck condenser tube leading into a receiving flask
# 1. Copper tripod stand on the left (centered at x = -0.08)
sx0 = -0.08
# Ring support at z = 0.12
ring_pts = [(sx0 + math.cos(2 * math.pi * i / 16) * 0.072, math.sin(2 * math.pi * i / 16) * 0.072, 0.12) for i in range(17)]
add_tube(bm, uv_layer, ring_pts, 0.007, segs=6, samples=16, mat_idx=0, cap_start=False, cap_end=False)
# 3 splayed copper legs from ring to table z=0
for i in range(3):
    a = math.radians(30 + i * 120)
    add_tube(bm, uv_layer, [(sx0 + math.cos(a) * 0.070, math.sin(a) * 0.070, 0.12), (sx0 + math.cos(a) * 0.092, math.sin(a) * 0.092, 0.0)], 0.007, segs=6, samples=2, mat_idx=0)
def shift_rings(rings, dx):
    for r in rings:
        for v in r:
            v.co.x += dx

# Small copper burner dish on table beneath the flask
burner_prof = [(0.002, 0.000), (0.045, 0.000), (0.048, 0.028), (0.036, 0.034), (0.002, 0.034)]
shift_rings(add_lathe(bm, uv_layer, burner_prof, segs=12, mat_fn=0), sx0)

# 2. Translucent round glass boiling flask resting in the tripod ring (bottom at z=0.095, center at z=0.165)
flask_prof = [
    (0.036, 0.095),
    (0.068, 0.125),
    (0.078, 0.165),
    (0.066, 0.208),
    (0.032, 0.236),
    (0.032, 0.265),
]
shift_rings(add_hollow_lathe(bm, uv_layer, flask_prof, wall_thickness=0.0035, floor_z=0.100, segs=14, mat_fn=1), sx0)

# Glowing teal-emerald liquid inside the boiling flask
liq_prof = [(0.002, 0.102), (0.062, 0.125), (0.072, 0.165), (0.064, 0.185), (0.002, 0.185)]
shift_rings(add_lathe(bm, uv_layer, liq_prof, segs=14, mat_fn=2), sx0)

# 3. Copper alembic dome helm capping the boiling flask + curved swan-neck condenser tube
helm_prof = [
    (0.034, 0.258),
    (0.046, 0.276),
    (0.044, 0.305),
    (0.024, 0.326),
    (0.010, 0.335),
    (0.002, 0.336),
]
shift_rings(add_lathe(bm, uv_layer, helm_prof, segs=14, mat_fn=0), sx0)

# Swan-neck copper condenser tube arching over to the receiving flask at x = +0.14
neck_pts = [
    (sx0 + 0.012, 0.0, 0.328),
    (sx0 + 0.065, 0.0, 0.345),
    ( 0.045,      0.0, 0.285),
    ( 0.110,      0.0, 0.205),
    ( 0.140,      0.0, 0.145),
]
add_tube(bm, uv_layer, neck_pts, 0.008, segs=8, samples=12, mat_idx=0)

# 4. Smaller glass receiving flask resting on the table at x = +0.14
rx0 = 0.14
rec_prof = [
    (0.032, 0.000),
    (0.048, 0.032),
    (0.048, 0.068),
    (0.022, 0.105),
    (0.018, 0.145),
]
shift_rings(add_hollow_lathe(bm, uv_layer, rec_prof, wall_thickness=0.003, floor_z=0.005, segs=12, mat_fn=1), rx0)
# Distilled liquid pooling in the receiving flask
rliq_prof = [(0.002, 0.006), (0.042, 0.030), (0.043, 0.052), (0.002, 0.052)]
shift_rings(add_lathe(bm, uv_layer, rliq_prof, segs=12, mat_fn=2), rx0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="alembic",
        materials=[
            {"name": "tp_alem_copper", "rgba": [0.76, 0.42, 0.22, 1.0], "roughness": 0.32, "metallic": 0.88, "tint": [0.85, 0.48, 0.26]},
            {"name": "tp_alem_glass",  "rgba": [0.86, 0.94, 0.94, 0.34], "roughness": 0.08, "alpha": 0.34, "ior": 1.50},
            {"name": "tp_alem_liquid", "rgba": [0.14, 0.72, 0.56, 1.0], "roughness": 0.15, "tint": [0.18, 0.85, 0.66]},
        ],
        donor_map={
            "tp_alem_copper": "gold_band",
            "tp_alem_glass":  "glass_smooth",
            "tp_alem_liquid": "ceramic_cream",
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
