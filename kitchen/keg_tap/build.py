from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Tabletop horizontal wooden ale keg on a low cradle with twin iron hoops and a brass tap spigot
# Low wooden cradle blocks
for sx in (-0.090, 0.090):
    add_box(bm, uv_layer, (0.032, 0.210, 0.065), (sx, 0.0, 0.032), mat_idx=0, bevel=0.003, uv_scale=2.5)

# Horizontal bulged keg barrel along X (centered at z=0.145)
KEG_PROF = [
    (0.098, -0.155, 0), (0.106, -0.145, 0),
    (0.112, -0.105, 1), (0.116, -0.102, 1), (0.116, -0.078, 1), (0.114, -0.075, 0),
    (0.122,  0.000, 0),
    (0.114,  0.075, 1), (0.116,  0.078, 1), (0.116,  0.102, 1), (0.112,  0.105, 0),
    (0.106,  0.145, 0), (0.098,  0.155, 0),
]
k_rings = [
    [bm.verts.new((x, r * math.cos(2 * math.pi * k / 18), 0.145 + r * math.sin(2 * math.pi * k / 18))) for k in range(18)]
    for r, x, _ in KEG_PROF
]
connect_rings(bm, uv_layer, k_rings, mat_fn=lambda i: KEG_PROF[i][2], u_fn=2.0)
cap_ring(bm, uv_layer, k_rings[0], 0, flip=True)
cap_ring(bm, uv_layer, k_rings[-1], 0)

# Brass tap spigot protruding from +X face with connected valve stem & cross-handle
add_tube(bm, uv_layer, [(0.150, 0.0, 0.105), (0.205, 0.0, 0.105), (0.212, 0.0, 0.082)], [0.011, 0.009, 0.007], segs=8, samples=6, mat_idx=2)
add_tube(bm, uv_layer, [(0.190, 0.0, 0.105), (0.190, 0.0, 0.126)], 0.005, segs=6, samples=2, mat_idx=2)
add_box(bm, uv_layer, (0.010, 0.042, 0.010), (0.190, 0.0, 0.128), mat_idx=2, bevel=0.002)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="keg_tap",
        materials=[
            {"name": "tp_keg_wood",  "rgba": [0.48, 0.30, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_keg_iron",  "rgba": [0.24, 0.25, 0.27, 1.0], "roughness": 0.44, "metallic": 0.82},
            {"name": "tp_keg_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.86},
        ],
        donor_map={
            "tp_keg_wood":  "wood_dark",
            "tp_keg_iron":  "iron_forged",
            "tp_keg_brass": "gold_ornate",
        },
        size_units=38,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
