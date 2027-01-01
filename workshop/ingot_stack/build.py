from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Pyramid stack of 6 cast trapezoidal metal ingots (3 on bottom row, 2 on middle, 1 gold ingot on top) resting flush on each other
def add_ingot(cx, cy, z_bot, yaw_deg, mat_idx):
    # Cast trapezoidal bar: bottom (0.18 x 0.072), top (0.15 x 0.050), height 0.042
    hb, ht = 0.0, 0.042
    bw, bd = 0.090, 0.036
    tw, td = 0.074, 0.024
    yaw = math.radians(yaw_deg)
    ca, sa = math.cos(yaw), math.sin(yaw)

    def v_pt(lx, ly, lz):
        return bm.verts.new((lx * ca - ly * sa + cx, lx * sa + ly * ca + cy, z_bot + lz))

    b = [v_pt(-bw, -bd, hb), v_pt(bw, -bd, hb), v_pt(bw, bd, hb), v_pt(-bw, bd, hb)]
    t = [v_pt(-tw, -td, ht), v_pt(tw, -td, ht), v_pt(tw, td, ht), v_pt(-tw, td, ht)]
    faces = [
        (b[3], b[2], b[1], b[0]),
        (t[0], t[1], t[2], t[3]),
        (b[0], b[1], t[1], t[0]),
        (b[1], b[2], t[2], t[1]),
        (b[2], b[3], t[3], t[2]),
        (b[3], b[0], t[0], t[3]),
    ]
    for q in faces:
        f = bm.faces.new(q)
        f.material_index = mat_idx
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 4.0, loop.vert.co.y * 4.0 + loop.vert.co.z * 4.0)

# Bottom row (z = 0.0): 3 iron ingots
add_ingot(0.0, -0.078, 0.0,  1.5, 0)
add_ingot(0.0,  0.000, 0.0, -1.0, 0)
add_ingot(0.0,  0.078, 0.0,  2.0, 0)
# Middle row (z = 0.042): 2 iron ingots resting directly on bottom row
add_ingot(0.0, -0.039, 0.042, -1.5, 0)
add_ingot(0.0,  0.039, 0.042,  1.2, 0)
# Top row (z = 0.084): 1 gleaming gold ingot crowning the stack
add_ingot(0.0,  0.000, 0.084, -2.5, 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="ingot_stack",
        materials=[
            {"name": "tp_ingot_iron", "rgba": [0.30, 0.32, 0.35, 1.0], "roughness": 0.36, "metallic": 0.90},
            {"name": "tp_ingot_gold", "rgba": [0.88, 0.70, 0.22, 1.0], "roughness": 0.24, "metallic": 0.94},
        ],
        donor_map={
            "tp_ingot_iron": "iron_forged",
            "tp_ingot_gold": "gold_ornate",
        },
        size_units=24,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
