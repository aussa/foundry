from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Small open wooden crate packed full with 45 scattered forged iron nails mounded naturally inside
# 1. Hollow open wooden box (0.20w x 0.14d x 0.075h)
add_box(bm, uv_layer, (0.200, 0.140, 0.010), (0.0, 0.0, 0.005), mat_idx=0, uv_scale=3.0)
for sy in (-0.065, 0.065):
    add_box(bm, uv_layer, (0.200, 0.010, 0.068), (0.0, sy, 0.044), mat_idx=0, uv_scale=3.0)
for sx in (-0.095, 0.095):
    add_box(bm, uv_layer, (0.010, 0.120, 0.068), (sx, 0.0, 0.044), mat_idx=0, uv_scale=3.0)

# 2. Dense bed of dark iron nails filling the lower half + 45 individual 3D forged iron nails piled & crisscrossing on top!
add_box(bm, uv_layer, (0.178, 0.118, 0.036), (0.0, 0.0, 0.028), mat_idx=1, uv_scale=5.0)
for i in range(45):
    # Deterministic golden-angle / grid jittered positions across the box, mounded slightly higher in the center
    u = ((i * 29 + 7) % 45) / 44.0
    v = ((i * 17 + 13) % 45) / 44.0
    nx = -0.068 + u * 0.136
    ny = -0.042 + v * 0.084
    center_boost = max(0.0, 1.0 - (nx / 0.085) ** 2 - (ny / 0.055) ** 2) * 0.014
    nz = 0.046 + center_boost + (i % 4) * 0.0035
    ang = (i * 53 + 19) % 360
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    dx, dy = ca * 0.020, sa * 0.020
    tilt_z = ((i % 5) - 2) * 0.0022
    add_tube(bm, uv_layer, [(nx - dx, ny - dy, nz - tilt_z), (nx + dx, ny + dy, nz + tilt_z)], [0.0020, 0.0007], segs=5, samples=2, mat_idx=1)
    add_sphere(bm, uv_layer, (nx - dx, ny - dy, nz - tilt_z), 0.0044, segs=6, rings=4, scale=(1.0, 1.0, 0.5), mat_idx=1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="nail_box",
        materials=[
            {"name": "tp_nbox_wood", "rgba": [0.46, 0.30, 0.16, 1.0], "roughness": 0.80},
            {"name": "tp_nbox_iron", "rgba": [0.22, 0.23, 0.26, 1.0], "roughness": 0.44, "metallic": 0.88},
        ],
        donor_map={
            "tp_nbox_wood": "wood_plank",
            "tp_nbox_iron": "iron_forged",
        },
        size_units=21,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
