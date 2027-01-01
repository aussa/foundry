from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# 3-panel folding wooden & cream-fabric room divider: panels meet edge-to-edge with brass hinges!
from mathutils import Euler

ANG = math.radians(16.0)
PW = 0.56
DX = PW * math.cos(ANG)  # Exact horizontal spacing so adjacent panel stiles touch seamlessly!
HY = PW * 0.5 * math.sin(ANG)

def add_panel(cx, cy, ang_rad):
    rot = Euler((0.0, 0.0, ang_rad), "XYZ").to_matrix()
    c = Vector((cx, cy, 0.0))
    def box_rot(size, loc, mat_idx):
        sx, sy, sz = size
        ret = bmesh.ops.create_cube(bm, size=1.0)
        vs = set(ret["verts"])
        for v in vs:
            v.co = c + rot @ Vector((v.co.x * sx + loc[0], v.co.y * sy + loc[1], v.co.z * sz + loc[2]))
        for f in bm.faces:
            if all(v in vs for v in f.verts):
                f.material_index = mat_idx
                for lp in f.loops:
                    lp[uv_layer].uv = (lp.vert.co.x * 1.5 + 0.5, lp.vert.co.z * 1.5)
    box_rot((0.52, 0.022, 1.66), (0.0, 0.0, 0.88), 1)
    box_rot((0.56, 0.036, 0.05), (0.0, 0.0, 1.71), 0)
    box_rot((0.56, 0.036, 0.05), (0.0, 0.0, 0.08), 0)
    box_rot((0.04, 0.036, 1.72), (-0.26, 0.0, 0.86), 0)
    box_rot((0.04, 0.036, 1.72), ( 0.26, 0.0, 0.86), 0)

add_panel(-DX, 0.0,  ANG)
add_panel(0.0, 0.0, -ANG)
add_panel( DX, 0.0,  ANG)

# 4 brass folding hinges connecting the 3 panels at their exact meeting joints
for jx, jy in ((-DX * 0.5, HY), (DX * 0.5, -HY)):
    for jz in (0.38, 1.38):
        add_box(bm, uv_layer, (0.028, 0.044, 0.065), (jx, jy, jz), mat_idx=2, bevel=0.003, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="screen_divider",
        materials=[
            {"name": "tp_sdiv_wood",  "rgba": [0.42, 0.25, 0.13, 1.0], "roughness": 0.78},
            {"name": "tp_sdiv_cloth", "rgba": [0.90, 0.86, 0.76, 1.0], "roughness": 0.88},
            {"name": "tp_sdiv_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.30, "metallic": 0.85},
        ],
        donor_map={
            "tp_sdiv_wood":  "wood_dark",
            "tp_sdiv_cloth": "ceramic_cream",
            "tp_sdiv_brass": "gold_ornate",
        },
        size_units=174,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
