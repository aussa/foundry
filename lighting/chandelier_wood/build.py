from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Rustic wagon-wheel tavern chandelier: heavy iron-banded wooden wheel, 6 radial spokes, 6 wax candles, and 3 iron chains
# Wooden wheel rim (open-bottom hollow hoop at z = 0.0..0.095)
add_hollow_lathe(bm, uv_layer, [(0.540, 0.000), (0.540, 0.095)], wall_thickness=0.055, segs=24, mat_fn=0, open_bottom=True)
# Central wooden hub
add_lathe(bm, uv_layer, [(0.085, -0.020), (0.095, 0.048), (0.085, 0.115)], segs=12, mat_fn=0)

# 6 radial wooden spokes + 6 iron candle cups & wax candles around the wheel rim
for i in range(6):
    a = math.radians(i * 60)
    ca, sa = math.cos(a), math.sin(a)
    add_tube(bm, uv_layer, [(0.080 * ca, 0.080 * sa, 0.048), (0.495 * ca, 0.495 * sa, 0.048)], 0.018, segs=6, samples=2, mat_idx=0)
    cx, cy = 0.512 * ca, 0.512 * sa
    # Iron drip saucer + wax candle
    add_tube(bm, uv_layer, [(cx, cy, 0.095), (cx, cy, 0.115)], [0.045, 0.048], segs=10, samples=2, mat_idx=1)
    add_tube(bm, uv_layer, [(cx, cy, 0.115), (cx, cy, 0.245)], [0.020, 0.018], segs=8, samples=2, mat_idx=2)

# 3 iron suspension chains rising from wheel rim to ceiling ring (z = 0.92)
for i in range(3):
    a = math.radians(i * 120 + 30)
    add_tube(bm, uv_layer, [(0.512 * math.cos(a), 0.512 * math.sin(a), 0.095), (0.018 * math.cos(a), 0.018 * math.sin(a), 0.920)], 0.009, segs=5, samples=6, mat_idx=1)
r_pts = [(0.045 * math.cos(2 * math.pi * k / 10), 0.0, 0.955 + 0.045 * math.sin(2 * math.pi * k / 10)) for k in range(11)]
add_tube(bm, uv_layer, r_pts, 0.009, segs=6, samples=11, mat_idx=1, cap_start=False, cap_end=False)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="chandelier_wood",
        materials=[
            {"name": "tp_chand_wood", "rgba": [0.44, 0.26, 0.14, 1.0], "roughness": 0.80},
            {"name": "tp_chand_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.44, "metallic": 0.86},
            {"name": "tp_chand_wax",  "rgba": [0.92, 0.88, 0.78, 1.0], "roughness": 0.55},
        ],
        donor_map={
            "tp_chand_wood": "wood_dark",
            "tp_chand_iron": "iron_forged",
            "tp_chand_wax":  "ceramic_cream",
        },
        size_units=108,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
