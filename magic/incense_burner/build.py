from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Ornate standing brass/gold perforated temple incense burner (censer): flared pedestal foot,
# hollow brass incense bowl with glowing coals inside, arched perforated dome lid with spire finial, and 3 side lug rings
# 1. Turned brass pedestal base & hollow lower censer bowl (z = 0..0.18)
base_prof = [(0.002, 0.0), (0.082, 0.0), (0.078, 0.016), (0.036, 0.036), (0.026, 0.085), (0.055, 0.110), (0.002, 0.110)]
add_lathe(bm, uv_layer, base_prof, segs=14, mat_idx=0)
bowl_prof = [(0.055, 0.105), (0.105, 0.140), (0.112, 0.180)]
add_hollow_lathe(bm, uv_layer, bowl_prof, wall_thickness=0.010, floor_z=0.118, segs=16, mat_idx=0)

# Glowing incense ember bed inside the bowl
add_lathe(bm, uv_layer, [(0.002, 0.125), (0.085, 0.125), (0.072, 0.165), (0.002, 0.172)], segs=12, mat_idx=1)

# 2. Perforated arched brass dome lid (6 curved ribs rising from rim z=0.18 to crown finial z=0.29 so you see the glowing coals through the vents!)
for i in range(6):
    a = 2.0 * math.pi * i / 6.0
    ca, sa = math.cos(a), math.sin(a)
    rib_pts = [(ca * 0.105, sa * 0.105, 0.180), (ca * 0.085, sa * 0.085, 0.235), (ca * 0.025, sa * 0.025, 0.280)]
    add_tube(bm, uv_layer, rib_pts, 0.008, segs=6, samples=6, mat_idx=0)
# Top crown ring & pointed finial spire
add_lathe(bm, uv_layer, [(0.002, 0.275), (0.032, 0.275), (0.022, 0.295), (0.008, 0.345), (0.002, 0.355)], segs=10, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="incense_burner",
        materials=[
            {"name": "tp_inc_brass", "rgba": [0.80, 0.62, 0.22, 1.0], "roughness": 0.30, "metallic": 0.90},
            {"name": "tp_inc_ember", "rgba": [0.95, 0.36, 0.08, 1.0], "roughness": 0.35, "tint": [1.00, 0.42, 0.12]},
        ],
        donor_map={
            "tp_inc_brass": "gold_ornate",
            "tp_inc_ember": "ceramic_cream",
        },
        size_units=36,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
