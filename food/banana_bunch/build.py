from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
RING_VERTS, N_SEGS = 10, 14

def add_finger(y_off, z_off, yaw_deg, pitch_deg, scale_len):
    yaw, pitch = math.radians(yaw_deg), math.radians(pitch_deg)
    cy, sy = math.cos(yaw), math.sin(yaw)

    def spine(t):
        angle = math.radians(-56 + 114 * t)
        R = 0.128 * scale_len
        lx = R * math.sin(angle)
        lz = R * (1.0 - math.cos(angle)) + 0.018
        # Smoothly converge all 5 stems into one shared union point at t=1.0
        conv = (1.0 - t) ** 1.4
        ly = y_off * conv
        x = lx * cy - ly * sy
        y = lx * sy + ly * cy
        z = lz + z_off * conv + math.sin(pitch) * conv * 0.025
        # Blend final stem segment into exact shared tip
        if t > 0.80:
            u = (t - 0.80) / 0.20
            u = u * u * (3.0 - 2.0 * u)
            target = Vector((0.122, 0.0, 0.118))
            return Vector((x, y, z)).lerp(target, u)
        return Vector((x, y, z))

    def rad(t):
        if t < 0.025: return 0.004 + (t / 0.025) * 0.004
        if t < 0.16: return 0.008 + math.sin(((t - 0.025) / 0.135) * math.pi * 0.5) * 0.012
        if t < 0.76: return 0.020 + 0.0025 * math.sin(((t - 0.16) / 0.60) * math.pi)
        u = (t - 0.76) / 0.24
        return 0.020 * (1.0 - u) + 0.008 * u

    ts = [0.0, 0.025] + [0.025 + 0.975 * i / (N_SEGS - 1) for i in range(1, N_SEGS)]
    pts = [spine(t) for t in ts]
    side = Vector((-sy, cy, 0.0)).normalized()
    rings = []
    for i, t in enumerate(ts):
        tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == N_SEGS else pts[i + 1] - pts[i - 1])).normalized()
        up = tang.cross(side).normalized()
        r = rad(t)
        rings.append([
            bm.verts.new(pts[i] + (side * math.cos(2 * math.pi * k / RING_VERTS) + up * math.sin(2 * math.pi * k / RING_VERTS))
                         * (r * (1.0 + (0.075 * math.cos(10 * math.pi * k / RING_VERTS) if 0.07 <= t <= 0.80 else 0.0))))
            for k in range(RING_VERTS)
        ])
    connect_rings(bm, uv_layer, rings, lambda i: 2 if i == 0 else (1 if i >= N_SEGS - 2 else 0))
    cap_ring(bm, uv_layer, rings[0], 2, flip=True, uv=(0.5, 0.0))
    cap_ring(bm, uv_layer, rings[-1], 1, uv=(0.5, 1.0))

for y_off, z_off, yaw_deg, pitch_deg, sc in (
    (-0.048, 0.000, -10, -4, 0.97),
    ( 0.000, 0.000,   0,  0, 1.01),
    ( 0.048, 0.000,  10, -4, 0.97),
    (-0.025, 0.030,  -6,  8, 0.94),
    ( 0.025, 0.030,   6,  8, 0.94),
):
    add_finger(y_off, z_off, yaw_deg, pitch_deg, sc)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="banana_bunch",
        materials=[
            {"name": "tp_banana_peel", "rgba": [0.86, 0.60, 0.22, 1.0], "roughness": 0.55},
            {"name": "tp_banana_stem", "rgba": [0.40, 0.35, 0.19, 1.0], "roughness": 0.85},
            {"name": "tp_banana_tip",  "rgba": [0.28, 0.19, 0.12, 1.0], "roughness": 0.85},
        ],
        donor_map={
            "tp_banana_peel": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
            "tp_banana_stem": ["/res/Stage/D_MN05/R07_00.arc", "model.bmd", "F_ki01"],
            "tp_banana_tip":  ["/res/Stage/R_SP109/R03_00.arc", "model.bmd", "H_wood"],
        },
        size_units=22,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
