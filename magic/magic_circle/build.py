from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Highly detailed flat glowing arcane floor seal / magic circle (1.64m diameter, z = 0..0.014):
# triple concentric cyan & gold rings, interlocking 6-pointed star, 6 orbital node circles, inner diamond core, and 18 angular rune glyphs
z0 = 0.006
# 1. Triple concentric glowing rings
for r, rad_t, mat in ((0.80, 0.018, 0), (0.64, 0.012, 1), (0.42, 0.010, 0), (0.18, 0.012, 1)):
    pts = [(math.cos(2 * math.pi * i / 36) * r, math.sin(2 * math.pi * i / 36) * r, z0) for i in range(37)]
    add_tube(bm, uv_layer, pts, (0.005, rad_t), segs=6, samples=36, mat_idx=mat, cap_start=False, cap_end=False)

# 2. Interlocking 6-pointed arcane star (2 overlapping triangles) + inner rotated square
for offset in (0.0, 60.0):
    tri = [(math.cos(math.radians(offset + i * 120)) * 0.63, math.sin(math.radians(offset + i * 120)) * 0.63, z0) for i in range(4)]
    add_tube(bm, uv_layer, tri, (0.004, 0.012), segs=5, samples=4, mat_idx=0)
sq = [(math.cos(math.radians(45 + i * 90)) * 0.41, math.sin(math.radians(45 + i * 90)) * 0.41, z0) for i in range(5)]
add_tube(bm, uv_layer, sq, (0.004, 0.009), segs=5, samples=5, mat_idx=1)

# 3. 6 orbital arcane node circles at the 6 star vertices
for i in range(6):
    a = math.radians(i * 60)
    cx, cy = math.cos(a) * 0.63, math.sin(a) * 0.63
    npts = [(cx + math.cos(2 * math.pi * k / 12) * 0.085, cy + math.sin(2 * math.pi * k / 12) * 0.085, z0 + 0.001) for k in range(13)]
    add_tube(bm, uv_layer, npts, (0.004, 0.008), segs=5, samples=12, mat_idx=1, cap_start=False, cap_end=False)

# 4. 18 angular TP-style rune glyphs arranged in the outer ring band (r = 0.66..0.77)
for i in range(18):
    a = 2.0 * math.pi * i / 18.0
    ca, sa = math.cos(a), math.sin(a)
    px, py = -sa, ca
    # Radial stroke + angled hook
    add_tube(bm, uv_layer, [(ca * 0.67, sa * 0.67, z0), (ca * 0.77, sa * 0.77, z0)], (0.004, 0.008), segs=4, samples=2, mat_idx=0)
    sgn = 1.0 if i % 2 == 0 else -1.0
    add_tube(bm, uv_layer, [(ca * 0.72, sa * 0.72, z0), (ca * 0.75 + px * sgn * 0.04, sa * 0.75 + py * sgn * 0.04, z0)], (0.004, 0.007), segs=4, samples=2, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="magic_circle",
        materials=[
            {"name": "tp_mcir_cyan", "rgba": [0.18, 0.90, 0.88, 1.0], "roughness": 0.15, "tint": [0.22, 0.98, 0.95]},
            {"name": "tp_mcir_gold", "rgba": [0.92, 0.74, 0.22, 1.0], "roughness": 0.25, "metallic": 0.85},
        ],
        donor_map={
            "tp_mcir_cyan": "ceramic_cream",
            "tp_mcir_gold": "gold_ornate",
        },
        size_units=164,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
