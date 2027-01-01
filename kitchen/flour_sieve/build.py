from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Round wooden flour sieve: open-bottom bentwood hoop with fine see-through wire mesh (no solid plate underneath!)
add_hollow_lathe(
    bm, uv_layer,
    outer_profile=[(0.125, 0.000), (0.126, 0.072)],
    wall_thickness=0.008, segs=22, mat_fn=0, u_fn=3.0, open_bottom=True,
)
# Fine see-through wire mesh stretched across the open bottom (z = 0.014)
for i in range(-8, 9):
    off = i * 0.013
    if abs(off) < 0.114:
        span = 2.0 * math.sqrt(max(0.001, 0.118 ** 2 - off ** 2))
        add_box(bm, uv_layer, (span, 0.0012, 0.0012), (0.0, off, 0.014), mat_idx=1, uv_scale=4.0)
        add_box(bm, uv_layer, (0.0012, span, 0.0012), (off, 0.0, 0.014), mat_idx=1, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="flour_sieve",
        materials=[
            {"name": "tp_sieve_wood", "rgba": [0.60, 0.42, 0.24, 1.0], "roughness": 0.80, "wrap": "mirror"},
            {"name": "tp_sieve_mesh", "rgba": [0.68, 0.68, 0.70, 1.0], "roughness": 0.42, "metallic": 0.75, "tint": [0.85, 0.85, 0.85]},
        ],
        donor_map={
            "tp_sieve_wood": "wood_plank",
            "tp_sieve_mesh": "iron_forged",
        },
        size_units=25,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
