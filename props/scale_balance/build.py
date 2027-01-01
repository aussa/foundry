from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Merchant's brass balance scale: turned pedestal pillar, horizontal balance beam, and twin suspended weighing pans
PILLAR = [(0.072, 0.000), (0.076, 0.012), (0.056, 0.028), (0.018, 0.050), (0.012, 0.295), (0.020, 0.315), (0.006, 0.345)]
add_lathe(bm, uv_layer, PILLAR, segs=16, mat_fn=0, u_fn=2.0)

# Horizontal balance beam across X (z = 0.305)
add_tube(bm, uv_layer, [(-0.165, 0.0, 0.305), (0.165, 0.0, 0.305)], [0.005, 0.008, 0.005], segs=8, samples=5, mat_idx=0)

# Twin suspended brass weighing pans + 3 suspension cords each
for sx in (-0.155, 0.155):
    # Shallow pan dish at z = 0.135
    add_hollow_lathe(bm, uv_layer, [(0.036, 0.132), (0.058, 0.145), (0.064, 0.155)], wall_thickness=0.004, floor_z=0.138, segs=14, mat_fn=0)
    for v in bm.verts:
        pass
    # Translate only the newly created pan? Cleaner: build pan directly centered at sx
    for i in range(3):
        a = math.radians(i * 120)
        add_tube(bm, uv_layer, [(sx, 0.0, 0.305), (sx + 0.055 * math.cos(a), 0.055 * math.sin(a), 0.155)], 0.0022, segs=4, samples=2, mat_idx=0)
'''


def build():
    # Override GEOMETRY so both pans are centered at sx = -0.155 and +0.155
    geom = r'''
PILLAR = [(0.072, 0.000), (0.076, 0.012), (0.056, 0.028), (0.018, 0.050), (0.012, 0.295), (0.020, 0.315), (0.006, 0.345)]
add_lathe(bm, uv_layer, PILLAR, segs=16, mat_fn=0, u_fn=2.0)
add_tube(bm, uv_layer, [(-0.165, 0.0, 0.305), (0.165, 0.0, 0.305)], [0.005, 0.008, 0.005], segs=8, samples=5, mat_idx=0)
for sx in (-0.155, 0.155):
    pan_prof = [(0.032, 0.134), (0.056, 0.146), (0.062, 0.156), (0.056, 0.156), (0.048, 0.144)]
    p_rings = [[bm.verts.new((sx + r * math.cos(2 * math.pi * k / 14), r * math.sin(2 * math.pi * k / 14), z)) for k in range(14)] for r, z in pan_prof]
    connect_rings(bm, uv_layer, p_rings, 0)
    cap_ring(bm, uv_layer, p_rings[0], 0, flip=True)
    cap_ring(bm, uv_layer, p_rings[-1], 0)
    for i in range(3):
        a = math.radians(i * 120)
        add_tube(bm, uv_layer, [(sx, 0.0, 0.305), (sx + 0.055 * math.cos(a), 0.055 * math.sin(a), 0.155)], 0.0022, segs=4, samples=2, mat_idx=0)
'''
    build_asset(
        out_dir=HERE,
        name="scale_balance",
        materials=[
            {"name": "tp_scale_brass", "rgba": [0.80, 0.62, 0.22, 1.0], "roughness": 0.26, "metallic": 0.88},
        ],
        donor_map={"tp_scale_brass": "gold_ornate"},
        size_units=36,
        geometry_code=geom,
    )


if __name__ == "__main__":
    build()
