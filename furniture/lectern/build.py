from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Scholar/temple wooden reading lectern: stepped pedestal base, central column, angled reading desk with book-stop lip
add_box(bm, uv_layer, (0.520, 0.460, 0.065), (0.0, 0.0, 0.032), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.380, 0.340, 0.055), (0.0, 0.0, 0.092), mat_idx=0, bevel=0.006, uv_scale=2.0)
add_box(bm, uv_layer, (0.160, 0.160, 0.960), (0.0, 0.0, 0.595), mat_idx=0, bevel=0.008, uv_scale=1.8)

# Sloped reading desk (tilted 24 deg toward -Y)
from mathutils import Euler
rot = Euler((math.radians(24.0), 0.0, 0.0), "XYZ").to_matrix()
c = Vector((0.0, -0.02, 1.12))
ret = bmesh.ops.create_cube(bm, size=1.0)
for v in ret["verts"]:
    v.co = c + rot @ Vector((v.co.x * 0.62, v.co.y * 0.44, v.co.z * 0.036))
# Book-stop lip at bottom edge of sloped desk
ret2 = bmesh.ops.create_cube(bm, size=1.0)
for v in ret2["verts"]:
    v.co = c + rot @ Vector((v.co.x * 0.62, v.co.y * 0.026 - 0.205, v.co.z * 0.036 + 0.024))
for f in bm.faces:
    if f.material_index == 0 and f.calc_center_median().z > 1.00:
        f.material_index = 1
        for lp in f.loops:
            lp[uv_layer].uv = (lp.vert.co.x * 2.0 + 0.5, lp.vert.co.y * 2.0 + 0.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="lectern",
        materials=[
            {"name": "tp_lect_base", "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.80},
            {"name": "tp_lect_desk", "rgba": [0.54, 0.36, 0.18, 1.0], "roughness": 0.74},
        ],
        donor_map={
            "tp_lect_base": "wood_dark",
            "tp_lect_desk": "wood_plank",
        },
        size_units=124,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
