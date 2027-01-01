#!/usr/bin/env python3
"""Build Twilight Princess rolled canvas bedroll (tight spiral sleeping mat with twin leather straps & brass buckles)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Rolled canvas & wool traveler's bedroll lying along X (0.74m long, 0.24m diameter)
# 1. Outer rolled canvas cylinder (slightly oval/squashed from gravity at z = 0..0.22)
add_tube(
    bm, uv_layer,
    [(-0.37, 0.0, 0.11), (-0.18, 0.0, 0.11), (0.0, 0.0, 0.11), (0.18, 0.0, 0.11), (0.37, 0.0, 0.11)],
    [(0.110, 0.118), (0.105, 0.112), (0.112, 0.120), (0.105, 0.112), (0.110, 0.118)],
    segs=16, samples=10, mat_idx=0,
)

# 2. Inner wool blanket spiral rings visible at both ends (±X = ±0.372)
for sx in (-0.374, 0.374):
    for r_ring, m_idx in [(0.088, 1), (0.062, 0), (0.036, 1)]:
        pts = [(sx, r_ring * 1.05 * math.cos(2 * math.pi * j / 14), 0.11 + r_ring * 0.96 * math.sin(2 * math.pi * j / 14)) for j in range(15)]
        add_tube(bm, uv_layer, pts, 0.011, segs=5, samples=14, mat_idx=m_idx)

# 3. Twin leather cinch straps with brass buckles wrapped around the roll
for sx in (-0.21, 0.21):
    strap_pts = [(sx, 0.116 * math.cos(2 * math.pi * j / 16), 0.11 + 0.110 * math.sin(2 * math.pi * j / 16)) for j in range(17)]
    add_tube(bm, uv_layer, strap_pts, (0.008, 0.018), segs=6, samples=16, mat_idx=2)
    # Brass buckle on top
    add_box(bm, uv_layer, (0.044, 0.042, 0.016), (sx, 0.0, 0.224), mat_idx=3, bevel=0.003)

# Leather carry handle spanning between the two straps on top
add_tube(bm, uv_layer, [(-0.21, 0.0, 0.224), (-0.10, 0.0, 0.255), (0.10, 0.0, 0.255), (0.21, 0.0, 0.224)], (0.007, 0.014), segs=6, samples=8, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="bedroll",
        materials=[
            {"name": "tp_bed_canvas",  "rgba": [0.72, 0.62, 0.44, 1.0], "roughness": 0.90, "tint": [0.72, 0.62, 0.44]},
            {"name": "tp_bed_blanket", "rgba": [0.58, 0.24, 0.18, 1.0], "roughness": 0.92, "tint": [0.58, 0.24, 0.18]},
            {"name": "tp_bed_leather", "rgba": [0.36, 0.22, 0.12, 1.0], "roughness": 0.65, "tint": [0.36, 0.22, 0.12]},
            {"name": "tp_bed_brass",   "rgba": [0.84, 0.66, 0.26, 1.0], "roughness": 0.32, "metallic": 0.85, "tint": [0.84, 0.66, 0.26]},
        ],
        donor_map={
            "tp_bed_canvas":  "ceramic_cream",
            "tp_bed_blanket": "ceramic_cream",
            "tp_bed_leather": "wood_dark",
            "tp_bed_brass":   "gold_ornate",
        },
        size_units=78,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
