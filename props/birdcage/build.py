from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed hanging wrought-iron domed birdcage: base tray, 12 arched bars, 2 horizontal rings, top hanging ring,
# wooden perch extending cleanly into the iron bars (zero floating!), and a small brass seed cup.
add_lathe(bm, uv_layer, [(0.140, 0.000), (0.148, 0.032), (0.142, 0.042)], segs=18, mat_fn=0, u_fn=2.0)
# Two horizontal reinforcement rings + dome crown + top hanging ring
add_hollow_lathe(bm, uv_layer, [(0.144, 0.140), (0.144, 0.152)], wall_thickness=0.005, segs=18, mat_fn=0, open_bottom=True)
add_hollow_lathe(bm, uv_layer, [(0.144, 0.275), (0.144, 0.287)], wall_thickness=0.005, segs=18, mat_fn=0, open_bottom=True)
add_lathe(bm, uv_layer, [(0.034, 0.420), (0.038, 0.440), (0.012, 0.455)], segs=12, mat_fn=0)
# Top hanging ring
hr_pts = [(0.022 * math.cos(2 * math.pi * k / 10), 0.0, 0.475 + 0.022 * math.sin(2 * math.pi * k / 10)) for k in range(11)]
add_tube(bm, uv_layer, hr_pts, 0.0038, segs=5, samples=11, mat_idx=0, cap_start=False, cap_end=False)

# 12 arched iron cage bars rising from base to dome crown
for i in range(12):
    a = 2 * math.pi * i / 12.0
    ca, sa = math.cos(a), math.sin(a)
    pts = [(0.142 * ca, 0.142 * sa, 0.038), (0.142 * ca, 0.142 * sa, 0.285), (0.105 * ca, 0.105 * sa, 0.375), (0.032 * ca, 0.032 * sa, 0.428)]
    add_tube(bm, uv_layer, pts, 0.0032, segs=4, samples=8, mat_idx=0)

# Wooden perch extending ALL THE WAY to the iron bars (-0.144 to +0.144) so it is firmly attached!
add_tube(bm, uv_layer, [(-0.144, 0.0, 0.146), (0.144, 0.0, 0.146)], 0.007, segs=6, samples=2, mat_idx=1)

# Small hollow brass seed/water feeder cup clipped directly onto the cage bar at +Y (zero floating!)
c_rings = [[bm.verts.new((r * math.cos(2 * math.pi * k / 10), 0.118 + r * math.sin(2 * math.pi * k / 10), z)) for k in range(10)] for r, z in [(0.018, 0.075), (0.022, 0.105), (0.018, 0.105), (0.014, 0.082)]]
connect_rings(bm, uv_layer, c_rings, 2)
cap_ring(bm, uv_layer, c_rings[0], 2, flip=True)
cap_ring(bm, uv_layer, c_rings[-1], 2)
# Brass clip bracket attaching the cup directly to the iron bar at y = 0.142
add_box(bm, uv_layer, (0.012, 0.024, 0.014), (0.0, 0.138, 0.095), mat_idx=2, uv_scale=4.0)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="birdcage",
        materials=[
            {"name": "tp_cage_iron",  "rgba": [0.22, 0.23, 0.25, 1.0], "roughness": 0.42, "metallic": 0.86},
            {"name": "tp_cage_wood",  "rgba": [0.54, 0.36, 0.20, 1.0], "roughness": 0.80},
            {"name": "tp_cage_brass", "rgba": [0.78, 0.60, 0.20, 1.0], "roughness": 0.28, "metallic": 0.85},
        ],
        donor_map={
            "tp_cage_iron":  "iron_forged",
            "tp_cage_wood":  "wood_plank",
            "tp_cage_brass": "gold_ornate",
        },
        size_units=50,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
