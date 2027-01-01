from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wavy dried jerky strip resting flat along X
xs = [-0.095, -0.065, -0.032, 0.000, 0.032, 0.065, 0.095]
ws = [ 0.016,  0.022,  0.020, 0.024, 0.019, 0.021, 0.014]
zs = [ 0.005,  0.009,  0.006, 0.010, 0.006, 0.008, 0.005]
rings = []
for x, w, z in zip(xs, ws, zs):
    rings.append([
        bm.verts.new((x,  w, z + 0.004)),
        bm.verts.new((x, -w, z + 0.004)),
        bm.verts.new((x, -w, z - 0.004)),
        bm.verts.new((x,  w, z - 0.004)),
    ])
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="jerky_strip",
        materials=[
            {"name": "tp_jerky_meat", "rgba": [0.36, 0.16, 0.10, 1.0], "roughness": 0.72},
        ],
        donor_map={
            "tp_jerky_meat": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        },
        size_units=19,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
