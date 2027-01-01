#!/usr/bin/env python3
"""Build Twilight Princess floating pond lily pad (notched circular green pad with upturned rim & pink lotus blossom)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
import math
import bmesh

# Notched circular floating lily pad (0.64m diameter)
segs = 22
r_pad = 0.32
top_ring, bot_ring = [], []
for i in range(segs + 1):
    # Sweep from +15 deg to +345 deg leaving a classic V-notch at +X
    a = math.radians(14.0 + (332.0 * i / segs))
    ca, sa = math.cos(a), math.sin(a)
    top_ring.append(bm.verts.new((r_pad * ca, r_pad * sa, 0.022)))
    bot_ring.append(bm.verts.new((r_pad * ca, r_pad * sa, 0.004)))

tc = bm.verts.new((0.0, 0.0, 0.012))
bc = bm.verts.new((0.0, 0.0, 0.000))
for i in range(segs):
    bm.faces.new((tc, top_ring[i], top_ring[i+1])).material_index = 0
    bm.faces.new((bc, bot_ring[i+1], bot_ring[i])).material_index = 0
    bm.faces.new((bot_ring[i], bot_ring[i+1], top_ring[i+1], top_ring[i])).material_index = 0
# Cap V-notch edges
bm.faces.new((bc, bot_ring[0], top_ring[0], tc)).material_index = 0
bm.faces.new((tc, top_ring[-1], bot_ring[-1], bc)).material_index = 0

# Delicate pink-and-gold lotus blossom resting near the center
for i in range(8):
    a = (i / 8.0) * 2.0 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(-0.04, 0.02, 0.02), (-0.04 + 0.07 * ca, 0.02 + 0.07 * sa, 0.065), (-0.04 + 0.10 * ca, 0.02 + 0.10 * sa, 0.085)], [(0.006, 0.026), (0.006, 0.030), (0.002, 0.006)], segs=4, samples=3, mat_idx=1)
add_sphere(bm, uv_layer, (-0.04, 0.02, 0.045), 0.026, segs=8, rings=4, mat_idx=2)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
'''

def build():
    build_asset(
        out_dir=HERE,
        name="lily_pad",
        materials=[
            {"name": "tp_lily_pad",   "rgba": [0.28, 0.54, 0.22, 1.0], "roughness": 0.65, "tint": [0.28, 0.54, 0.22]},
            {"name": "tp_lily_petal", "rgba": [0.92, 0.62, 0.72, 1.0], "roughness": 0.55, "tint": [0.92, 0.62, 0.72]},
            {"name": "tp_lily_core",  "rgba": [0.94, 0.80, 0.24, 1.0], "roughness": 0.60, "tint": [0.94, 0.80, 0.24]},
        ],
        donor_map={"tp_lily_pad": "foliage_green", "tp_lily_petal": "ceramic_cream", "tp_lily_core": "ceramic_cream"},
        size_units=68,
        geometry_code=GEOMETRY,
    )

if __name__ == "__main__":
    build()
