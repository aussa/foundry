from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Wall backplate
ret = bmesh.ops.create_cube(bm, size=1.0)
for v in ret["verts"]:
    v.co.x = v.co.x * 0.025
    v.co.y = v.co.y * 0.090
    v.co.z = v.co.z * 0.220
for f in bm.faces:
    if all(v in ret["verts"] for v in f.verts):
        f.material_index = 0
        for lp in f.loops:
            lp[uv_layer].uv = (lp.vert.co.y * 4, lp.vert.co.z * 4)

# Curved iron bracket arm extending along -X (away from right wall)
side = Vector((0.0, 1.0, 0.0))
pts = sample_curve([(0.0, 0.0, -0.05), (-0.12, 0.0, -0.02), (-0.22, 0.0, 0.06), (-0.26, 0.0, 0.14)], 10)
a_rings = []
for i, p in enumerate(pts):
    tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == len(pts) - 1 else pts[i + 1] - pts[i - 1])).normalized()
    nrm = tang.cross(side).normalized()
    a_rings.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / 8) + side * math.sin(2 * math.pi * k / 8)) * 0.011) for k in range(8)])
connect_rings(bm, uv_layer, a_rings, 0)

# Sconce bowl & glowing torch/lantern core at (-0.26, 0, 0.14)
cup = [(0.012, 0.13), (0.048, 0.155), (0.062, 0.195), (0.054, 0.205), (0.036, 0.165)]
c_rings = [[bm.verts.new((-0.26 + r * math.cos(2 * math.pi * k / 12), r * math.sin(2 * math.pi * k / 12), z)) for k in range(12)] for r, z in cup]
connect_rings(bm, uv_layer, c_rings, 0)
cap_ring(bm, uv_layer, c_rings[-1], 0)

# Flame / warm lantern glass core
fl = [(0.024, 0.17), (0.036, 0.21), (0.026, 0.27), (0.004, 0.31)]
f_rings = [[bm.verts.new((-0.26 + r * math.cos(2 * math.pi * k / 10), r * math.sin(2 * math.pi * k / 10), z)) for k in range(10)] for r, z in fl]
connect_rings(bm, uv_layer, f_rings, 1)
cap_ring(bm, uv_layer, f_rings[-1], 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="torch_wall",
        materials=[
            {"name": "tp_sconce_iron",  "rgba": [0.18, 0.18, 0.20, 1.0], "roughness": 0.45, "metallic": 0.85},
            {"name": "tp_sconce_flame", "rgba": [1.00, 0.68, 0.22, 1.0], "roughness": 0.20},
        ],
        donor_map={
            "tp_sconce_iron":  ["/res/Stage/D_MN08/R00_00.arc", "model.bmd", "L8_Floor_060711b"],
            "tp_sconce_flame": ["/res/Object/P_PCNDL.arc", "p_pcndl.bmd", "P_gold"],
        },
        size_units=45,
        geometry_code=GEOMETRY,
        ground=False,
    )


if __name__ == "__main__":
    build()
