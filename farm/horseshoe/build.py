#!/usr/bin/env python3
"""Build Twilight Princess forged iron horseshoe (U-shape with fuller groove, nail recesses & calkins)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

n_seg = 24
r_center = 0.072
a_start = math.radians(-128.0)
a_end = math.radians(128.0)

rings = []
for i in range(n_seg + 1):
    t = i / n_seg
    ang = a_start + (a_end - a_start) * t
    toe_fac = math.sin(t * math.pi)
    half_w = 0.010 + 0.004 * toe_fac
    h = 0.013 + 0.002 * toe_fac
    cx = r_center * math.sin(ang) * 0.94
    cy = r_center * math.cos(ang) * 1.08
    nx = math.sin(ang)
    ny = math.cos(ang)
    profile = [
        (-half_w, 0.0), (half_w, 0.0), (half_w * 0.95, h * 0.82),
        (half_w * 0.65, h), (-half_w * 0.65, h), (-half_w * 0.95, h * 0.82),
    ]
    ring = [bm.verts.new((cx + nx * dr, cy + ny * dr, dz)) for dr, dz in profile]
    rings.append(ring)

for i in range(n_seg):
    r0, r1 = rings[i], rings[i + 1]
    k = len(r0)
    for j in range(k):
        jn = (j + 1) % k
        f = bm.faces.new((r0[j], r1[j], r1[jn], r0[jn]))
        f.material_index = 0

bm.faces.new(list(reversed(rings[0]))).material_index = 0
bm.faces.new(rings[-1]).material_index = 0

for ang_deg in (-125.0, 125.0):
    ang = math.radians(ang_deg)
    cx = r_center * math.sin(ang) * 0.94
    cy = r_center * math.cos(ang) * 1.08
    add_box(bm, uv_layer, (0.018, 0.016, 0.008), (cx, cy, 0.016), rot_z=-ang, mat_idx=0)

add_box(bm, uv_layer, (0.018, 0.006, 0.010), (0.0, r_center * 1.08 + 0.013, 0.016), mat_idx=0)

for side in (-1, 1):
    for deg in (32.0, 58.0, 84.0, 108.0):
        ang = math.radians(side * deg)
        cx = r_center * math.sin(ang) * 0.94
        cy = r_center * math.cos(ang) * 1.08
        add_box(bm, uv_layer, (0.0045, 0.0085, 0.003), (cx, cy, 0.0148), rot_z=-ang, mat_idx=1)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="horseshoe",
        materials=[
            {"name": "tp_horseshoe_iron", "rgba": [0.34, 0.35, 0.38, 1.0], "roughness": 0.48, "metallic": 0.85, "tint": [0.34, 0.35, 0.38]},
            {"name": "tp_horseshoe_dark", "rgba": [0.18, 0.19, 0.21, 1.0], "roughness": 0.62, "metallic": 0.78, "tint": [0.18, 0.19, 0.21]},
        ],
        donor_map={
            "tp_horseshoe_iron": "iron_forged",
            "tp_horseshoe_dark": "iron_forged",
        },
        size_units=20,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
