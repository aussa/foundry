from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Standalone bioluminescent cyan-blue cave mushroom: gently curved glowing stalk and domed fluted cyan cap
add_tube(bm, uv_layer, [(0.0, 0.0, 0.000), (0.004, 0.002, 0.055), (0.010, 0.003, 0.115), (0.006, 0.000, 0.155)], [0.020, 0.015, 0.013, 0.016], segs=12, samples=8, mat_idx=0)

# Domed bioluminescent cyan cap with pale underside gills
CAP = [(0.016, 0.142, 0), (0.058, 0.146, 0), (0.072, 0.154, 1), (0.066, 0.178, 1), (0.044, 0.198, 1), (0.016, 0.208, 1), (0.004, 0.210, 1)]
rings = [
    [bm.verts.new((0.006 + r * (1.0 + 0.04 * math.cos(9 * 2 * math.pi * k / 20)) * math.cos(2 * math.pi * k / 20),
                   r * (1.0 + 0.04 * math.cos(9 * 2 * math.pi * k / 20)) * math.sin(2 * math.pi * k / 20), z))
     for k in range(20)]
    for r, z, _ in CAP
]
connect_rings(bm, uv_layer, rings, mat_fn=lambda i: CAP[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="glow_mushroom",
        materials=[
            {"name": "tp_gmush_stem", "rgba": [0.76, 0.90, 0.92, 1.0], "roughness": 0.55, "tint": [0.78, 0.94, 0.98]},
            {"name": "tp_gmush_cap",  "rgba": [0.18, 0.78, 0.94, 1.0], "roughness": 0.28, "tint": [0.18, 0.82, 0.98]},
        ],
        donor_map={
            "tp_gmush_stem": "ceramic_cream",
            "tp_gmush_cap":  "ceramic_cream",
        },
        size_units=21,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
