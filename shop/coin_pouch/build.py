from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Partially open hollow leather coin pouch with cinch cord and a pile of golden coins nestled inside the open mouth
# 1. Hollow leather pouch with wider open ruffled top mouth
pouch_outer = [
    (0.048, 0.000),
    (0.068, 0.022),
    (0.072, 0.056),
    (0.060, 0.092),
    (0.044, 0.116),  # semi-cinched open neck
    (0.056, 0.140),  # open ruffled collar
]
add_hollow_lathe(bm, uv_layer, pouch_outer, wall_thickness=0.006, floor_z=0.010, segs=14, mat_fn=0)

# 2. Cinch drawstring cord wrapped around the semi-open neck + hanging cord ends
pts = [(math.cos(2 * math.pi * i / 14) * 0.047, math.sin(2 * math.pi * i / 14) * 0.047, 0.114) for i in range(15)]
add_tube(bm, uv_layer, pts, 0.004, segs=5, samples=14, mat_idx=1, cap_start=False, cap_end=False)
add_tube(bm, uv_layer, [(0.0, -0.047, 0.114), (-0.018, -0.068, 0.088), (-0.024, -0.078, 0.056)], 0.0032, segs=5, samples=5, mat_idx=1)
add_tube(bm, uv_layer, [(0.0, -0.047, 0.114), ( 0.018, -0.066, 0.090), ( 0.026, -0.074, 0.060)], 0.0032, segs=5, samples=5, mat_idx=1)

# 3. Mound of golden coins inside the open pouch, visible right up to the open mouth
mound_prof = [(0.002, 0.085), (0.042, 0.085), (0.036, 0.112), (0.020, 0.122), (0.002, 0.124)]
add_lathe(bm, uv_layer, mound_prof, segs=12, mat_fn=2)

# Individual tilted golden coins nestled on top of the mound inside the open mouth
coins = [
    ( 0.000,  0.000, 0.125,  12.0,  -8.0),
    (-0.016,  0.012, 0.121, -18.0,  14.0),
    ( 0.018,  0.010, 0.120,  22.0,  10.0),
    (-0.014, -0.015, 0.119,  15.0, -20.0),
    ( 0.015, -0.016, 0.118, -14.0, -16.0),
    ( 0.002,  0.022, 0.115, -24.0,   6.0),
    (-0.024, -0.002, 0.114,  10.0,  25.0),
]
for cx, cy, cz, rx_d, ry_d in coins:
    # Tilted coin disc
    rx, ry = math.radians(rx_d), math.radians(ry_d)
    nx = math.sin(ry) * 0.0022
    ny = -math.sin(rx) * 0.0022
    nz = math.cos(rx) * math.cos(ry) * 0.0022
    add_tube(bm, uv_layer, [(cx - nx, cy - ny, cz - nz), (cx + nx, cy + ny, cz + nz)], 0.012, segs=10, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="coin_pouch",
        materials=[
            {"name": "tp_cpouch_leather", "rgba": [0.42, 0.24, 0.13, 1.0], "roughness": 0.78, "tint": [0.55, 0.32, 0.18]},
            {"name": "tp_cpouch_cord",    "rgba": [0.72, 0.60, 0.38, 1.0], "roughness": 0.86, "tint": [0.80, 0.68, 0.44]},
            {"name": "tp_cpouch_gold",    "rgba": [0.88, 0.70, 0.20, 1.0], "roughness": 0.25, "metallic": 0.92},
        ],
        donor_map={
            "tp_cpouch_leather": "wood_dark",
            "tp_cpouch_cord":    "wicker_woven",
            "tp_cpouch_gold":    "gold_ornate",
        },
        size_units=16,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
