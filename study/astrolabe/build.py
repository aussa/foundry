from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate brass armillary astrolabe on a turned pedestal base: outer meridian ring, tilted equatorial & ecliptic rings, central axis rod & brass sphere
# Turned brass pedestal base
base_prof = [
    (0.000, 0.000),
    (0.072, 0.000),
    (0.070, 0.012),
    (0.052, 0.020),
    (0.020, 0.032),
    (0.015, 0.068),
    (0.024, 0.080),
    (0.014, 0.095),
    (0.000, 0.095),
]
add_lathe(bm, uv_layer, base_prof, segs=14, mat_fn=0)

cz = 0.215
def add_ring(radius, tube_r, rx_deg, ry_deg, rz_deg, segs=24, mat_idx=0):
    rx, ry, rz = math.radians(rx_deg), math.radians(ry_deg), math.radians(rz_deg)
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    czr, szr = math.cos(rz), math.sin(rz)
    pts = []
    for i in range(segs + 1):
        a = 2.0 * math.pi * i / segs
        x, y, z = math.cos(a) * radius, math.sin(a) * radius, 0.0
        # Rot X
        y1 = y * cx - z * sx
        z1 = y * sx + z * cx
        # Rot Y
        x2 = x * cy + z1 * sy
        z2 = -x * sy + z1 * cy
        # Rot Z
        x3 = x2 * czr - y1 * szr
        y3 = x2 * szr + y1 * czr
        pts.append((x3, y3, z2 + cz))
    add_tube(bm, uv_layer, pts, tube_r, segs=6, samples=segs, mat_idx=mat_idx, cap_start=False, cap_end=False)

# Outer vertical meridian ring (connected to pedestal at z = 0.095)
add_ring(0.120, 0.006, 90.0, 0.0, 0.0, segs=24, mat_idx=0)
# Perpendicular vertical colure ring
add_ring(0.108, 0.005, 90.0, 0.0, 90.0, segs=22, mat_idx=0)
# Horizontal equatorial ring
add_ring(0.108, 0.005, 0.0, 0.0, 0.0, segs=22, mat_idx=0)
# Tilted ecliptic band ring (23.5 deg)
add_ring(0.096, 0.0065, 23.5, 0.0, 0.0, segs=22, mat_idx=1)

# Tilted polar axis rod passing through the center and connecting to outer meridian ring
tilt = math.radians(23.5)
dx = 0.0
dy = math.sin(tilt) * 0.120
dz = math.cos(tilt) * 0.120
add_tube(bm, uv_layer, [(0.0, -dy, cz - dz), (0.0, dy, cz + dz)], 0.004, segs=6, samples=3, mat_idx=0)
# Central brass earth sphere
add_sphere(bm, uv_layer, (0.0, 0.0, cz), 0.022, segs=12, rings=8, mat_idx=1)
# Top finial knob
add_sphere(bm, uv_layer, (0.0, 0.0, cz + 0.126), 0.010, segs=8, rings=5, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="astrolabe",
        materials=[
            {"name": "tp_astro_brass", "rgba": [0.76, 0.58, 0.22, 1.0], "roughness": 0.30, "metallic": 0.88},
            {"name": "tp_astro_gold",  "rgba": [0.85, 0.68, 0.28, 1.0], "roughness": 0.25, "metallic": 0.90},
        ],
        donor_map={
            "tp_astro_brass": "gold_band",
            "tp_astro_gold":  "gold_ornate",
        },
        size_units=35,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
