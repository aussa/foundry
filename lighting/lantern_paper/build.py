from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Festive ribbed warm-red paper street lantern with dark wooden top/bottom collars, hanging loop, and gold bottom tassel
add_lathe(bm, uv_layer, [(0.055, 0.060), (0.062, 0.075), (0.055, 0.085)], segs=16, mat_fn=1)
add_lathe(bm, uv_layer, [(0.055, 0.345), (0.062, 0.355), (0.055, 0.370)], segs=16, mat_fn=1)

# Ribbed paper globe body
PROF = [(0.058, 0.085), (0.115, 0.125), (0.142, 0.180), (0.148, 0.215), (0.142, 0.250), (0.115, 0.305), (0.058, 0.345)]
rings = []
for ri, (r, z) in enumerate(PROF):
    rib = 1.0 + (0.035 if ri % 2 == 1 else -0.020)
    rings.append([bm.verts.new((r * rib * math.cos(2 * math.pi * k / 18), r * rib * math.sin(2 * math.pi * k / 18), z)) for k in range(18)])
connect_rings(bm, uv_layer, rings, 0, u_fn=2.0)

# Gold tassel hanging from bottom & hanging wire loop on top
add_lathe(bm, uv_layer, [(0.016, 0.000), (0.012, 0.045), (0.008, 0.060)], segs=10, mat_fn=2)
r_pts = [(0.022 * math.cos(2 * math.pi * k / 10), 0.0, 0.390 + 0.022 * math.sin(2 * math.pi * k / 10)) for k in range(11)]
add_tube(bm, uv_layer, r_pts, 0.0035, segs=5, samples=11, mat_idx=1, cap_start=False, cap_end=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="lantern_paper",
        materials=[
            {"name": "tp_lpaper_body",   "rgba": [0.90, 0.28, 0.16, 1.0], "roughness": 0.72, "tint": [0.96, 0.30, 0.18]},
            {"name": "tp_lpaper_wood",   "rgba": [0.24, 0.16, 0.10, 1.0], "roughness": 0.80},
            {"name": "tp_lpaper_tassel", "rgba": [0.82, 0.64, 0.20, 1.0], "roughness": 0.60},
        ],
        donor_map={
            "tp_lpaper_body":   "ceramic_cream",
            "tp_lpaper_wood":   "wood_dark",
            "tp_lpaper_tassel": "gold_ornate",
        },
        size_units=42,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
