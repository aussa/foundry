from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Coiled forged iron chain: 36 physically interlocking 3D oval iron links spaced at constant arc-length < 2*rx
from mathutils import Euler

def add_link(center, rot_eul, rx=0.025, ry=0.013, r_wire=0.0048):
    rot = Euler(rot_eul, "XYZ").to_matrix()
    c = Vector(center)
    pts = []
    for k in range(11):
        a = 2 * math.pi * k / 10.0
        local = Vector((rx * math.cos(a), ry * math.sin(a), 0.0))
        pts.append(c + rot @ local)
    add_tube(bm, uv_layer, pts, r_wire, segs=5, samples=11, mat_idx=0, cap_start=False, cap_end=False)

# Walk along a smooth Archimedean spiral at constant arc-length step = 0.032m (< 2*rx = 0.050m so every link interlocks!)
step = 0.032
a = 0.0
for i in range(36):
    r = 0.065 + 0.0085 * a
    cx, cy = r * math.cos(a), r * math.sin(a)
    # Tangent angle along spiral
    dr_da = 0.0085
    tx = dr_da * math.cos(a) - r * math.sin(a)
    ty = dr_da * math.sin(a) + r * math.cos(a)
    tang_ang = math.atan2(ty, tx)
    # Alternate roll 0 deg (flat) and 90 deg (vertical) so consecutive links visibly pass through each other!
    roll = 0.08 if i % 2 == 0 else math.pi * 0.5
    cz = 0.014 if i % 2 == 0 else 0.018
    add_link((cx, cy, cz), (roll, 0.0, tang_ang))
    a += step / max(0.05, math.hypot(r, dr_da))
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chain_coil",
        materials=[
            {"name": "tp_ccoil_iron", "rgba": [0.24, 0.25, 0.28, 1.0], "roughness": 0.44, "metallic": 0.86},
        ],
        donor_map={"tp_ccoil_iron": "iron_forged"},
        size_units=38,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
