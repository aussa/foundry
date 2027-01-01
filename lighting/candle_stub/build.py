from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Melted wax candle stub with organic melted wax drips pooled at base, concave top pool, and charred curved wick
PROF = [(0.036, 0.000), (0.032, 0.006), (0.025, 0.014), (0.024, 0.055), (0.022, 0.088), (0.016, 0.092), (0.010, 0.082)]
SEGS = 18
rings = []
for ri, (r, z) in enumerate(PROF):
    ring = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        drip = 1.0 + (0.14 * math.sin(5 * a) + 0.08 * math.cos(3 * a) if ri <= 1 else 0.04 * math.sin(4 * a))
        dz = 0.006 * math.sin(3 * a) if ri in (4, 5) else 0.0
        ring.append(bm.verts.new((r * drip * math.cos(a), r * drip * math.sin(a), z + dz)))
    rings.append(ring)
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)
cap_ring(bm, uv_layer, rings[0], 0, flip=True)
cap_ring(bm, uv_layer, rings[-1], 0)

# Charred curved wick
add_tube(bm, uv_layer, [(0.0, 0.0, 0.082), (0.002, 0.0, 0.096), (0.006, 0.002, 0.106)], 0.0018, segs=5, samples=4, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="candle_stub",
        materials=[
            {"name": "tp_cstub_wax",  "rgba": [0.92, 0.88, 0.78, 1.0], "roughness": 0.50},
            {"name": "tp_cstub_wick", "rgba": [0.12, 0.10, 0.09, 1.0], "roughness": 0.90},
        ],
        donor_map={
            "tp_cstub_wax":  "ceramic_cream",
            "tp_cstub_wick": "stone_dark",
        },
        size_units=11,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
