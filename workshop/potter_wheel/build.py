from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Foot-spun clay throwing potter's wheel: timber bench frame, vertical iron shaft, heavy lower flywheel,
# upper throwing wheelhead with a half-formed wet clay vase on top, and a small potter's seat
# 1. Timber frame: 4 vertical corner posts + top table deck + lower stretcher frame
for sx in (-0.34, 0.34):
    for sy in (-0.34, 0.34):
        add_box(bm, uv_layer, (0.056, 0.056, 0.72), (sx, sy, 0.36), mat_idx=0, uv_scale=2.0)
for sz in (0.14, 0.70):
    for sy in (-0.34, 0.34):
        add_box(bm, uv_layer, (0.74, 0.052, 0.052), (0.0, sy, sz), mat_idx=0, uv_scale=2.0)
    for sx in (-0.34, 0.34):
        add_box(bm, uv_layer, (0.052, 0.74, 0.052), (sx, 0.0, sz), mat_idx=0, uv_scale=2.0)
# Crossbar supporting the central spindle bearing
add_box(bm, uv_layer, (0.70, 0.08, 0.044), (0.0, 0.0, 0.14), mat_idx=0, uv_scale=2.0)
add_box(bm, uv_layer, (0.70, 0.08, 0.044), (0.0, 0.0, 0.70), mat_idx=0, uv_scale=2.0)

# 2. Vertical iron spindle shaft (z=0.14..0.82)
add_tube(bm, uv_layer, [(0.0, 0.0, 0.14), (0.0, 0.0, 0.82)], 0.018, segs=8, samples=2, mat_idx=1)
# Heavy lower kick-flywheel (z=0.20..0.27)
add_lathe(bm, uv_layer, [(0.002, 0.20), (0.30, 0.20), (0.30, 0.27), (0.002, 0.27)], segs=18, mat_idx=0)
# Upper throwing wheelhead (z=0.78..0.82)
add_lathe(bm, uv_layer, [(0.002, 0.78), (0.19, 0.78), (0.19, 0.82), (0.002, 0.82)], segs=16, mat_idx=0)

# 3. Half-formed wet hollow clay vase resting directly on the wheelhead (z=0.82)
vase_prof = [(0.055, 0.82), (0.085, 0.88), (0.082, 0.96), (0.048, 1.02), (0.058, 1.06)]
add_hollow_lathe(bm, uv_layer, vase_prof, wall_thickness=0.010, floor_z=0.835, segs=14, mat_idx=2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="potter_wheel",
        materials=[
            {"name": "tp_potw_wood", "rgba": [0.40, 0.26, 0.14, 1.0], "roughness": 0.78},
            {"name": "tp_potw_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.45, "metallic": 0.86},
            {"name": "tp_potw_clay", "rgba": [0.58, 0.36, 0.24, 1.0], "roughness": 0.48, "tint": [0.68, 0.44, 0.30]},
        ],
        donor_map={
            "tp_potw_wood": "wood_plank",
            "tp_potw_iron": "iron_forged",
            "tp_potw_clay": "ceramic_cream",
        },
        size_units=108,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
