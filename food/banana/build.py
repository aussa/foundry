from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
RING_VERTS, N_SEGS = 10, 14

def spine_point(t):
    angle = math.radians(-58 + 116 * t)
    R = 0.135
    x = R * math.sin(angle)
    z = R * (1.0 - math.cos(angle)) + 0.022 + (0.012 * ((t - 0.85) / 0.15) if t > 0.85 else 0.0)
    return Vector((x, 0.0, z))

def radius_at(t):
    if t < 0.05: return 0.004 + (t / 0.05) * 0.006
    if t < 0.16: return 0.010 + math.sin(((t - 0.05) / 0.11) * math.pi * 0.5) * 0.011
    if t < 0.82: return 0.021 + 0.002 * math.sin(((t - 0.16) / 0.66) * math.pi)
    if t < 0.92:
        u = (t - 0.82) / 0.10
        return 0.021 * (1.0 - u) + 0.006 * u
    return 0.006

ts = [i / N_SEGS for i in range(N_SEGS + 1)]
pts = [spine_point(t) for t in ts]
side = Vector((0.0, 1.0, 0.0))

rings = []
for i, t in enumerate(ts):
    tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == N_SEGS else pts[i + 1] - pts[i - 1])).normalized()
    up = tang.cross(side).normalized()
    r = radius_at(t)
    rings.append([
        bm.verts.new(pts[i] + (side * math.cos(2 * math.pi * k / RING_VERTS) + up * math.sin(2 * math.pi * k / RING_VERTS))
                     * (r * (1.0 + (0.06 * math.cos(10 * math.pi * k / RING_VERTS) if 0.08 <= t <= 0.86 else 0.0))))
        for k in range(RING_VERTS)
    ])

connect_rings(bm, uv_layer, rings, lambda i: 2 if i == 0 else (1 if i >= N_SEGS - 2 else 0))
cap_ring(bm, uv_layer, rings[0], 2, flip=True, uv=(0.5, 0.0))
cap_ring(bm, uv_layer, rings[-1], 1, uv=(0.5, 1.0))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="banana",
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
        size_units=18,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
