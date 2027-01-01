from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Husked ear of corn with distinct individual 3D maize kernels packed in rows around an inner cob core
# Inner golden-brown cob core
CORE_PROF = [
    (0.008, -0.106), (0.022, -0.095), (0.026, -0.055), (0.026, 0.025),
    (0.021,  0.078), (0.013,  0.104), (0.005,  0.112),
]
c_rings = [
    [bm.verts.new((x, r * math.cos(2 * math.pi * k / 14), 0.034 + r * math.sin(2 * math.pi * k / 14))) for k in range(14)]
    for r, x in CORE_PROF
]
connect_rings(bm, uv_layer, c_rings, 2, u_fn=2.0)
cap_ring(bm, uv_layer, c_rings[0], 2, flip=True)
cap_ring(bm, uv_layer, c_rings[-1], 2)

# Individual 3D maize kernels arranged in neat rows along the cob (14 rings x 12 columns = 168 distinct kernels)
def add_kernel(cx, cy, cz, rad_dir, rx, ry, rz):
    # Plump rounded pillow-shaped maize kernel (flat-topped frustum, no spiky tip!)
    up = Vector((1.0, 0.0, 0.0))
    tan = rad_dir.cross(up).normalized()
    c = Vector((cx, cy, cz))
    # Base ring (embedded in cob) and slightly narrower rounded top cap
    b0 = bm.verts.new(c + up * rx + tan * ry)
    b1 = bm.verts.new(c - up * rx + tan * ry)
    b2 = bm.verts.new(c - up * rx - tan * ry)
    b3 = bm.verts.new(c + up * rx - tan * ry)
    t0 = bm.verts.new(c + rad_dir * rz + up * (rx * 0.62) + tan * (ry * 0.62))
    t1 = bm.verts.new(c + rad_dir * rz - up * (rx * 0.62) + tan * (ry * 0.62))
    t2 = bm.verts.new(c + rad_dir * rz - up * (rx * 0.62) - tan * (ry * 0.62))
    t3 = bm.verts.new(c + rad_dir * rz + up * (rx * 0.62) - tan * (ry * 0.62))
    for quad_v in ((b0, b1, t1, t0), (b1, b2, t2, t1), (b2, b3, t3, t2), (b3, b0, t0, t3), (t0, t1, t2, t3)):
        f = bm.faces.new(quad_v)
        f.material_index = 0
        f.smooth = True
        for lp in f.loops:
            lp[uv_layer].uv = (0.5 + lp.vert.co.x * 2.0, 0.5 + lp.vert.co.y * 2.0)

ROWS = 14
COLS = 12
for ir in range(ROWS):
    t = (ir + 0.5) / ROWS
    x = -0.092 + 0.190 * t
    r_cob = 0.026 * (math.sin(math.pi * (0.12 + 0.80 * t)) ** 0.45)
    for ic in range(COLS):
        a = 2 * math.pi * (ic + 0.5 * (ir % 2)) / COLS
        rdir = Vector((0.0, math.cos(a), math.sin(a)))
        cy = r_cob * math.cos(a)
        cz = 0.034 + r_cob * math.sin(a)
        add_kernel(x, cy, cz, rdir, rx=0.0068, ry=0.0062, rz=0.0065)

# 5 peeled-back green husk leaves wrapping the base (-X end)
for i in range(5):
    a = math.radians(i * 72 + 20)
    rad = Vector((0.0, math.cos(a), math.sin(a)))
    tan = Vector((0.0, -math.sin(a), math.cos(a)))
    p0 = Vector((-0.104, 0.0, 0.034)) + rad * 0.015
    mid = Vector((-0.038, 0.0, 0.034)) + rad * 0.044
    tip = Vector(( 0.048, 0.0, 0.034)) + rad * 0.058
    add_card(bm, uv_layer, p0, mid + tan * 0.022, tip, mid - tan * 0.022, 1)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="corn_cob",
        materials=[
            {"name": "tp_corn_kernels", "rgba": [0.96, 0.80, 0.20, 1.0], "roughness": 0.44},
            {"name": "tp_corn_husk",    "rgba": [0.34, 0.56, 0.22, 1.0], "roughness": 0.74},
            {"name": "tp_corn_core",    "rgba": [0.70, 0.50, 0.22, 1.0], "roughness": 0.85},
        ],
        donor_map={
            "tp_corn_kernels": ["/res/Object/SnowSoup.arc", "y2ndsoup.bmd", "W_2ndSoup"],
            "tp_corn_husk":    ["/res/Stage/D_MN05A/R50_00.arc", "model.bmd", "Q_Moss_LT"],
            "tp_corn_core":    ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
        },
        size_units=22,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
