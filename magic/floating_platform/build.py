from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Mystical Twilight-style levitating octagonal stone platform:
# stepped carved stone rim with 8 corner buttresses & glowing cyan crystal nodes,
# top deck inlaid with an intricate glowing GOLD & CYAN arcane seal (concentric magic circles,
# central glowing golden Triforce emblem, 4 cardinal diamond rune sigils), and underside glowing crystal keel!
# 1. Stepped octagonal stone platform body & inverted-pyramid underside keel (z = 0.08..0.54)
plat_prof = [
    (0.002, 0.10), (0.28, 0.14), (0.56, 0.22), (0.84, 0.34),
    (1.04, 0.42), (1.04, 0.50), (0.92, 0.54), (0.002, 0.54),
]
add_lathe(bm, uv_layer, plat_prof, segs=8, mat_idx=0)

# 2. 8 carved stone corner buttress lugs with glowing cyan crystal pips
for i in range(8):
    a = 2.0 * math.pi * i / 8.0
    ca, sa = math.cos(a), math.sin(a)
    add_box(bm, uv_layer, (0.20, 0.20, 0.16), (ca * 0.96, sa * 0.96, 0.46), mat_idx=2, bevel=0.012, uv_scale=2.0)
    add_sphere(bm, uv_layer, (ca * 0.96, sa * 0.96, 0.555), 0.036, segs=8, rings=5, scale=(1.0, 1.0, 0.5), mat_idx=1)

# 3. Intricate magical top arcane seal (z = 0.545): concentric glowing cyan & gold circles + central golden Triforce + 4 cardinal rune diamonds
z_top = 0.545
for r_ring, r_t, mat in ((0.78, 0.018, 1), (0.64, 0.012, 3), (0.44, 0.014, 1)):
    pts = [(math.cos(2 * math.pi * i / 32) * r_ring, math.sin(2 * math.pi * i / 32) * r_ring, z_top) for i in range(33)]
    add_tube(bm, uv_layer, pts, (0.006, r_t), segs=6, samples=32, mat_idx=mat, cap_start=False, cap_end=False)

# Central glowing golden Triforce (3 equilateral triangles)
def add_tri(cx, cy, r_t, mat):
    pts = [(cx + math.cos(math.radians(90 + i * 120)) * r_t, cy + math.sin(math.radians(90 + i * 120)) * r_t, z_top + 0.002) for i in range(4)]
    add_tube(bm, uv_layer, pts, (0.006, 0.014), segs=5, samples=4, mat_idx=mat)

add_tri( 0.00,  0.14, 0.15, 3)
add_tri(-0.13, -0.09, 0.15, 3)
add_tri( 0.13, -0.09, 0.15, 3)

# 4 cardinal glowing cyan diamond sigils + 12 arcane rune ticks in the outer ring band
for i in range(4):
    a = 0.5 * math.pi * i
    cx, cy = math.cos(a) * 0.54, math.sin(a) * 0.54
    d_pts = [(cx + math.cos(0.5 * math.pi * k) * 0.07, cy + math.sin(0.5 * math.pi * k) * 0.07, z_top + 0.002) for k in range(5)]
    add_tube(bm, uv_layer, d_pts, (0.005, 0.011), segs=5, samples=5, mat_idx=1)
for i in range(12):
    a = 2.0 * math.pi * i / 12.0
    add_tube(bm, uv_layer, [(math.cos(a) * 0.66, math.sin(a) * 0.66, z_top), (math.cos(a) * 0.76, math.sin(a) * 0.76, z_top)], (0.005, 0.010), segs=4, samples=2, mat_idx=3)

# 4. Underside glowing levitation crystal spire & 4 glowing energy veins
add_lathe(bm, uv_layer, [(0.002, -0.14), (0.18, 0.06), (0.14, 0.14), (0.002, 0.16)], segs=6, mat_idx=1)
for i in range(4):
    a = 0.5 * math.pi * i
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(ca * 0.14, sa * 0.14, 0.06), (ca * 0.56, sa * 0.56, 0.22), (ca * 0.92, sa * 0.92, 0.40)], 0.018, segs=5, samples=4, mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="floating_platform",
        materials=[
            {"name": "tp_fplat_stone", "rgba": [0.34, 0.35, 0.38, 1.0], "roughness": 0.86},
            {"name": "tp_fplat_glow",  "rgba": [0.18, 0.90, 0.88, 1.0], "roughness": 0.16, "tint": [0.22, 0.98, 0.95]},
            {"name": "tp_fplat_trim",  "rgba": [0.26, 0.27, 0.30, 1.0], "roughness": 0.84, "tint": [0.68, 0.70, 0.74]},
            {"name": "tp_fplat_gold",  "rgba": [0.92, 0.74, 0.22, 1.0], "roughness": 0.24, "metallic": 0.88},
        ],
        donor_map={
            "tp_fplat_stone": "stone_dark",
            "tp_fplat_glow":  "ceramic_cream",
            "tp_fplat_trim":  "stone_dark",
            "tp_fplat_gold":  "gold_ornate",
        },
        size_units=210,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
