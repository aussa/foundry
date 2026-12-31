from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
PROFILE = [
    (0.11, 0.000), (0.14, 0.038), (0.16, 0.095), (0.17, 0.148),
    (0.182, 0.164), (0.162, 0.168), (0.152, 0.150), (0.132, 0.045),
]
SEGS = 24
rings = [
    [bm.verts.new((r * math.cos(2 * math.pi * k / SEGS), r * 1.22 * math.sin(2 * math.pi * k / SEGS), z)) for k in range(SEGS)]
    for r, z in PROFILE
]
connect_rings(bm, uv_layer, rings, 0, u_fn=3.0)
for ring, flip in ((rings[0], True), (rings[-1], False)):
    f = bm.faces.new(list(reversed(ring)) if flip else ring)
    f.material_index = 0
    for lp in f.loops:
        lp[uv_layer].uv = (0.5 + lp.vert.co.x * 2.5, 0.5 + lp.vert.co.y * 2.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="basket_wicker",
        materials=[{"name": "tp_basket_wicker", "rgba": [0.45, 0.30, 0.16, 1.0], "roughness": 0.80}],
        donor_map={"tp_basket_wicker": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_WoodWall"]},
        size_units=38,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
