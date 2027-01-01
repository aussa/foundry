from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Brass-rimmed magnifying glass lying flat on a desk: turned dark wood handle, brass ferrule, brass circular rim, and translucent convex glass lens
z_mid = 0.012
# Brass circular lens rim centered at (0, 0.065, z_mid)
rim_pts = []
n_rim = 24
r_lens = 0.052
for i in range(n_rim + 1):
    a = 2.0 * math.pi * i / n_rim
    rim_pts.append((math.cos(a) * r_lens, 0.065 + math.sin(a) * r_lens, z_mid))
add_tube(bm, uv_layer, rim_pts, 0.006, segs=8, samples=n_rim, mat_idx=0, cap_start=False, cap_end=False)

# Translucent convex glass lens inside the rim
lens_prof = [
    (0.002, z_mid - 0.006),
    (0.032, z_mid - 0.0045),
    (0.050, z_mid - 0.0015),
    (0.050, z_mid + 0.0015),
    (0.032, z_mid + 0.0045),
    (0.002, z_mid + 0.006),
]
rings = add_lathe(bm, uv_layer, lens_prof, segs=16, mat_fn=2)
for r in rings:
    for v in r:
        v.co.y += 0.065

# Brass ferrule connecting rim to handle
add_tube(bm, uv_layer, [(0.0, 0.014, z_mid), (0.0, -0.008, z_mid)], [0.007, 0.0085], segs=10, samples=2, mat_idx=0)
# Turned dark wood handle
handle_pts = [(0.0, -0.008, z_mid), (0.0, -0.035, z_mid), (0.0, -0.085, z_mid), (0.0, -0.118, z_mid)]
add_tube(bm, uv_layer, handle_pts, [0.008, 0.010, 0.012, 0.009], segs=10, samples=4, mat_idx=1)
# Brass end cap
add_sphere(bm, uv_layer, (0.0, -0.120, z_mid), 0.0095, segs=10, rings=6, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="magnifying_glass",
        materials=[
            {"name": "tp_mag_brass", "rgba": [0.78, 0.60, 0.24, 1.0], "roughness": 0.30, "metallic": 0.88},
            {"name": "tp_mag_wood",  "rgba": [0.30, 0.17, 0.10, 1.0], "roughness": 0.68},
            {"name": "tp_mag_glass", "rgba": [0.86, 0.94, 0.96, 0.32], "roughness": 0.06, "alpha": 0.32, "ior": 1.52},
        ],
        donor_map={
            "tp_mag_brass": "gold_band",
            "tp_mag_wood":  "wood_dark",
            "tp_mag_glass": "glass_smooth",
        },
        size_units=25,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
