from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wide hollow oval woven laundry basket with twin side rope handles
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.190, 0.000), (0.220, 0.065), (0.255, 0.180), (0.275, 0.280), (0.284, 0.298)],
    wall_thickness=0.016, floor_z=0.022, segs=22, mat_fn=0, u_fn=3.0,
)
# Stretch into an oval footprint (1.35x along X, 0.85x along Y)
for v in bm.verts:
    v.co.x *= 1.35
    v.co.y *= 0.85

# Twin side loop handles on +X and -X rim
for sx in (1.0, -1.0):
    add_tube(bm, uv_layer, [
        (sx * 0.372, -0.060, 0.292), (sx * 0.388, -0.048, 0.342),
        (sx * 0.388,  0.048, 0.342), (sx * 0.372,  0.060, 0.292),
    ], 0.011, segs=6, samples=8, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="basket_laundry",
        materials=[
            {"name": "tp_blaundry_wicker", "rgba": [0.64, 0.46, 0.24, 1.0], "roughness": 0.84, "wrap": "repeat"},
        ],
        donor_map={"tp_blaundry_wicker": "wood_plank"},
        size_units=78,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
