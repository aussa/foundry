from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Blacksmith's forged iron tongs lying flat: two crossed pivoted iron arms with curved gripping jaws, long reins, and central rivet pin
z_mid = 0.012
for side in (-1.0, 1.0):
    z_off = z_mid + side * 0.0035
    # Arm runs from gripping jaw tip (+Y) through pivot (0, 0.08) to long handle rein (-Y)
    pts = [
        (side * 0.012,  0.195, z_off),
        (side * 0.024,  0.145, z_off),
        (0.0,           0.085, z_off),
        (-side * 0.026, -0.040, z_off),
        (-side * 0.044, -0.215, z_off),
    ]
    add_tube(bm, uv_layer, pts, [0.006, 0.007, 0.009, 0.007, 0.006], segs=6, samples=8, mat_idx=0)
# Central forged rivet pin at pivot (0, 0.085)
add_tube(bm, uv_layer, [(0.0, 0.085, z_mid - 0.011), (0.0, 0.085, z_mid + 0.011)], 0.007, segs=8, samples=2, mat_idx=0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="tongs",
        materials=[
            {"name": "tp_tongs_iron", "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.46, "metallic": 0.88},
        ],
        donor_map={
            "tp_tongs_iron": "iron_forged",
        },
        size_units=42,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
