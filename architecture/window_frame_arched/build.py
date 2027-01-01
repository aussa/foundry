from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Stone arched castle window frame (1.20w x 1.85h): heavy beveled stone sill, left/right stone jambs,
# semicircular stone arch with raised keystone, recessed gothic iron mullion bars, and translucent leaded glass pane
# 1. Wide beveled stone sill (z = 0..0.14)
add_box(bm, uv_layer, (1.24, 0.34, 0.14), (0.0, 0.0, 0.07), mat_idx=0, bevel=0.014, uv_scale=1.5)
# 2. Left & right stone jamb piers (z = 0.14..1.24)
for sx in (-0.48, 0.48):
    add_box(bm, uv_layer, (0.20, 0.28, 1.10), (sx, 0.0, 0.69), mat_idx=0, bevel=0.012, uv_scale=1.5)
# 3. Semicircular stone arch spanning from (-0.48, 1.24) to (+0.48, 1.24) + raised keystone
arch_pts = [(math.cos(a) * 0.48, 0.0, 1.24 + math.sin(a) * 0.48) for a in [math.pi * (1.0 - i / 12.0) for i in range(13)]]
add_tube(bm, uv_layer, arch_pts, (0.10, 0.14), segs=8, samples=13, mat_idx=0)
add_box(bm, uv_layer, (0.16, 0.32, 0.22), (0.0, 0.0, 1.74), mat_idx=0, bevel=0.012, uv_scale=2.0)

# 4. Gothic forged iron mullion grid (2 vertical bars + 2 horizontal transoms)
for mx in (-0.16, 0.16):
    z_top = 1.24 + math.sqrt(max(0.0, 0.44**2 - mx**2))
    add_tube(bm, uv_layer, [(mx, 0.0, 0.14), (mx, 0.0, z_top)], 0.016, segs=6, samples=2, mat_idx=1)
for mz in (0.58, 1.02, 1.24):
    add_tube(bm, uv_layer, [(-0.42, 0.0, mz), (0.42, 0.0, mz)], 0.016, segs=6, samples=2, mat_idx=1)

# 5. Translucent leaded glass pane recessed in the window opening
add_box(bm, uv_layer, (0.78, 0.012, 1.12), (0.0, 0.0, 0.70), mat_idx=2, uv_scale=2.0)
add_tube(bm, uv_layer, [(0.0, -0.006, 1.24), (0.0, 0.006, 1.24)], 0.40, segs=16, samples=2, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="window_frame_arched",
        materials=[
            {"name": "tp_win_stone", "rgba": [0.42, 0.41, 0.39, 1.0], "roughness": 0.88},
            {"name": "tp_win_iron",  "rgba": [0.20, 0.21, 0.23, 1.0], "roughness": 0.44, "metallic": 0.88},
            {"name": "tp_win_glass", "rgba": [0.80, 0.92, 0.96, 0.16], "roughness": 0.04, "alpha": 0.16, "ior": 1.50},
        ],
        donor_map={
            "tp_win_stone": "stone_dark",
            "tp_win_iron":  "iron_forged",
            "tp_win_glass": "glass_smooth",
        },
        size_units=185,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
