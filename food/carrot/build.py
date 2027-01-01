from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tapered carrot root lying slightly curved along X (resting on ground)
SEGS = 12
spine = sample_curve([
    (-0.110, 0.000, 0.005),
    (-0.055, 0.003, 0.011),
    ( 0.010, -0.002, 0.018),
    ( 0.065, 0.001, 0.022),
    ( 0.095, 0.000, 0.021),
], 12)
radii = [0.003, 0.007, 0.011, 0.014, 0.017, 0.020, 0.022, 0.024, 0.025, 0.024, 0.020, 0.010]
up = Vector((0.0, 0.0, 1.0))

rings = []
for i, (p, r) in enumerate(zip(spine, radii)):
    tang = (spine[1] - spine[0] if i == 0 else (spine[-1] - spine[-2] if i == len(spine) - 1 else spine[i + 1] - spine[i - 1])).normalized()
    side = tang.cross(up).normalized()
    nrm = side.cross(tang).normalized()
    # Subtle organic horizontal ridge variation
    r_mod = r * (1.0 + 0.04 * math.sin(i * 2.4))
    rings.append([
        bm.verts.new(p + (side * math.cos(2 * math.pi * k / SEGS) + nrm * math.sin(2 * math.pi * k / SEGS)) * r_mod)
        for k in range(SEGS)
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=1.0, v_fn=lambda i, m: (i / 11.0, (i + 1) / 11.0))
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Feathery leafy green top: 5 radiating leaf cards sprouting from the crown
crown = spine[-1]
fronds = [
    ( 0.00,  0.00,  0.014, 0.075, 0.016),
    ( 0.00,  0.020, 0.012, 0.068, 0.015),
    ( 0.00, -0.020, 0.012, 0.068, 0.015),
    ( 0.00,  0.012, 0.028, 0.062, 0.014),
    ( 0.00, -0.012, 0.028, 0.062, 0.014),
]
for _, dy, dz, length, w in fronds:
    p0 = crown + Vector((-0.004, dy * 0.2, dz * 0.2))
    tip = crown + Vector((length, dy * 1.4, dz * 1.2))
    mid = (p0 + tip) * 0.5 + Vector((0.0, 0.0, 0.008))
    add_card(bm, uv_layer, p0, mid + Vector((0.0, w, 0.003)), tip, mid + Vector((0.0, -w, -0.003)), 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="carrot",
        materials=[
            {"name": "tp_carrot_root", "rgba": [0.88, 0.40, 0.10, 1.0], "roughness": 0.65},
            {"name": "tp_carrot_leaf", "rgba": [0.22, 0.52, 0.18, 1.0], "roughness": 0.72},
        ],
        donor_map={
            "tp_carrot_root": ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
            "tp_carrot_leaf": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_Leaf"],
        },
        size_units=26,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
