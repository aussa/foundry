from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Detailed cut cheese wedge with real 3D recessed Swiss-style holes on both cut faces and beveled wax rind
R = 0.165
H = 0.086
ANG = math.radians(48.0)
ARC_SEGS = 10
RAD_SEGS = 8
Z_SEGS = 5

def pt_wedge(t_rad, a, tz):
    # t_rad in [0, 1], tz in [0, 1]
    bulge = 1.0 + 0.028 * math.sin(math.pi * tz) * t_rad
    r = (0.006 + (R - 0.006) * t_rad) * bulge
    return Vector((-0.080 + r * math.cos(a), r * math.sin(a), H * tz))

# Build a clean subdivided grid for each of the two flat cut faces so we can sculpt real 3D holes into them
def build_cut_face(angle, flip_normal, holes):
    # Outward normal points away from y=0: for angle < 0 it points -Y, for angle > 0 it points +Y
    sign_out = 1.0 if angle > 0 else -1.0
    inward = Vector((math.sin(angle) * sign_out, -math.cos(angle) * sign_out, 0.0))
    grid = []
    for iz in range(Z_SEGS + 1):
        row = []
        tz = iz / Z_SEGS
        for ir in range(RAD_SEGS + 1):
            tr = ir / RAD_SEGS
            p = pt_wedge(tr, angle, tz)
            # Push vertices strictly inward into the wedge wherever they fall inside a hole sphere
            for hr, hz, h_rad, h_depth in holes:
                dr = (tr - hr) * R
                dz = (tz - hz) * H
                d = math.hypot(dr, dz)
                if d < h_rad and 0 < ir < RAD_SEGS and 0 < iz < Z_SEGS:
                    depth = h_depth * math.sqrt(max(0.0, 1.0 - (d / h_rad) ** 2))
                    p = p + inward * depth
            row.append(bm.verts.new(p))
        grid.append(row)
    for iz in range(Z_SEGS):
        for ir in range(RAD_SEGS):
            v00, v10 = grid[iz][ir], grid[iz][ir + 1]
            v11, v01 = grid[iz + 1][ir + 1], grid[iz + 1][ir]
            verts = (v00, v10, v11, v01) if not flip_normal else (v00, v01, v11, v10)
            f = bm.faces.new(verts)
            f.material_index = 0
            f.smooth = True
            for lp in f.loops:
                p = lp.vert.co
                lp[uv_layer].uv = (p.x * 4.0 + 0.5, (p.y + p.z) * 4.0 + 0.5)
    return grid

holes_side0 = [(0.38, 0.45, 0.024, 0.016), (0.68, 0.62, 0.028, 0.018), (0.76, 0.28, 0.018, 0.012)]
holes_side1 = [(0.32, 0.60, 0.022, 0.015), (0.58, 0.35, 0.028, 0.018), (0.80, 0.58, 0.020, 0.013)]

g0 = build_cut_face(-ANG * 0.5, flip_normal=False, holes=holes_side0)
g1 = build_cut_face( ANG * 0.5, flip_normal=True,  holes=holes_side1)

# Outer curved wax rind connecting g0[:][-1] to g1[:][-1]
rind_grid = []
for iz in range(Z_SEGS + 1):
    tz = iz / Z_SEGS
    row = [g0[iz][-1]]
    for ia in range(1, ARC_SEGS):
        a = -ANG * 0.5 + ANG * ia / ARC_SEGS
        row.append(bm.verts.new(pt_wedge(1.0, a, tz)))
    row.append(g1[iz][-1])
    rind_grid.append(row)

for iz in range(Z_SEGS):
    for ia in range(ARC_SEGS):
        f = bm.faces.new((rind_grid[iz][ia], rind_grid[iz][ia + 1], rind_grid[iz + 1][ia + 1], rind_grid[iz + 1][ia]))
        f.material_index = 1
        f.smooth = True
        for lp in f.loops:
            p = lp.vert.co
            lp[uv_layer].uv = (p.y * 4.0 + 0.5, p.z * 4.0 + 0.5)

# Front narrow blunted nose connecting g0[:][0] to g1[:][0]
for iz in range(Z_SEGS):
    f = bm.faces.new((g1[iz][0], g0[iz][0], g0[iz + 1][0], g1[iz + 1][0]))
    f.material_index = 0
    f.smooth = False
    for lp in f.loops:
        lp[uv_layer].uv = (0.5, lp.vert.co.z * 4.0)

# Top and bottom wax rind faces (fan/strip from g0 to g1 along the arc)
top_ring = [g0[-1][ir] for ir in range(RAD_SEGS + 1)] + rind_grid[-1][1:-1] + [g1[-1][ir] for ir in range(RAD_SEGS, -1, -1)]
bot_ring = [g0[0][ir] for ir in range(RAD_SEGS + 1)] + rind_grid[0][1:-1] + [g1[0][ir] for ir in range(RAD_SEGS, -1, -1)]

f_top = bm.faces.new(top_ring)
f_top.material_index = 1
for lp in f_top.loops:
    lp[uv_layer].uv = (lp.vert.co.x * 4.0 + 0.5, lp.vert.co.y * 4.0 + 0.5)

f_bot = bm.faces.new(list(reversed(bot_ring)))
f_bot.material_index = 1
for lp in f_bot.loops:
    lp[uv_layer].uv = (lp.vert.co.x * 4.0 + 0.5, lp.vert.co.y * 4.0 + 0.5)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="cheese_wedge",
        materials=[
            {"name": "tp_cheese_inner", "rgba": [0.95, 0.82, 0.36, 1.0], "roughness": 0.60},
            {"name": "tp_cheese_rind",  "rgba": [0.76, 0.46, 0.14, 1.0], "roughness": 0.45},
        ],
        donor_map={
            "tp_cheese_inner": ["/res/Object/SnowSoup.arc", "y2ndsoup.bmd", "W_2ndSoup"],
            "tp_cheese_rind":  ["/res/Object/SnowSoup.arc", "y3rdsoup.bmd", "W_3rdSoup"],
        },
        size_units=20,
        geometry_code=GEOMETRY,
        sharp_angle_deg=35.0,
    )


if __name__ == "__main__":
    build()
