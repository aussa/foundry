from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from blender_build import build_asset

GEOMETRY = r'''
# Set of 3 scattered bone/ivory six-sided dice with CARVED RECESSED PIPS (inset into each face, never protruding outside!)
def add_carved_die(cx, cy, yaw_deg, top_val, front_val, right_val):
    s = 0.026
    hs = s * 0.5
    yaw = math.radians(yaw_deg)
    ca, sa = math.cos(yaw), math.sin(yaw)

    def to_world(lx, ly, lz):
        return Vector((lx * ca - ly * sa + cx, lx * sa + ly * ca + cy, lz + hs))

    # Build a 3x3 subdivided face with recessed carved square dimples at the active pip cells!
    pip_patterns = {
        1: {(1, 1)},
        2: {(0, 0), (2, 2)},
        3: {(0, 0), (1, 1), (2, 2)},
        4: {(0, 0), (2, 0), (0, 2), (2, 2)},
        5: {(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)},
        6: {(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)},
    }

    # Solid inner dark core slightly smaller than the die so recessed dimples reveal dark carved cavities cleanly
    ret = bmesh.ops.create_cube(bm, size=1.0)
    for v in ret["verts"]:
        v.co = to_world(v.co.x * (s - 0.0028), v.co.y * (s - 0.0028), v.co.z * (s - 0.0028))
    for f in list({f for v in ret["verts"] for f in v.link_faces}):
        f.material_index = 1
        for loop in f.loops:
            loop[uv_layer].uv = (loop.vert.co.x * 8.0, loop.vert.co.y * 8.0)

    # Outer ivory shell built as 6 faces, each a 3x3 grid where pip cells have a carved square hole recessed inward!
    def build_face(origin_fn, val):
        pips = pip_patterns[val]
        cell = s / 3.0
        for r in range(3):
            for c in range(3):
                u0 = -hs + c * cell
                u1 = u0 + cell
                v0 = -hs + r * cell
                v1 = v0 + cell
                if (c, r) not in pips:
                    # Solid ivory tile
                    pts = [bm.verts.new(origin_fn(u0, v0, 0.0)), bm.verts.new(origin_fn(u1, v0, 0.0)),
                           bm.verts.new(origin_fn(u1, v1, 0.0)), bm.verts.new(origin_fn(u0, v1, 0.0))]
                    f = bm.faces.new(pts)
                    f.material_index = 0
                    for loop in f.loops:
                        loop[uv_layer].uv = (loop.vert.co.x * 8.0, loop.vert.co.y * 8.0)
                else:
                    # Ivory border frame around a recessed dark carved pit (depth = 0.0014 inward!)
                    pad = cell * 0.24
                    iu0, iu1 = u0 + pad, u1 - pad
                    iv0, iv1 = v0 + pad, v1 - pad
                    o = [bm.verts.new(origin_fn(u0, v0, 0.0)), bm.verts.new(origin_fn(u1, v0, 0.0)),
                         bm.verts.new(origin_fn(u1, v1, 0.0)), bm.verts.new(origin_fn(u0, v1, 0.0))]
                    inn = [bm.verts.new(origin_fn(iu0, iv0, 0.0)), bm.verts.new(origin_fn(iu1, iv0, 0.0)),
                           bm.verts.new(origin_fn(iu1, iv1, 0.0)), bm.verts.new(origin_fn(iu0, iv1, 0.0))]
                    dep = [bm.verts.new(origin_fn(iu0, iv0, -0.0014)), bm.verts.new(origin_fn(iu1, iv0, -0.0014)),
                           bm.verts.new(origin_fn(iu1, iv1, -0.0014)), bm.verts.new(origin_fn(iu0, iv1, -0.0014))]
                    for k in range(4):
                        kn = (k + 1) % 4
                        f_rim = bm.faces.new((o[k], o[kn], inn[kn], inn[k]))
                        f_rim.material_index = 0
                        f_wall = bm.faces.new((inn[k], inn[kn], dep[kn], dep[k]))
                        f_wall.material_index = 1
                        for ff in (f_rim, f_wall):
                            for loop in ff.loops:
                                loop[uv_layer].uv = (loop.vert.co.x * 8.0, loop.vert.co.y * 8.0)
                    f_bot = bm.faces.new((dep[0], dep[1], dep[2], dep[3]))
                    f_bot.material_index = 1
                    for loop in f_bot.loops:
                        loop[uv_layer].uv = (loop.vert.co.x * 8.0, loop.vert.co.y * 8.0)

    # 6 faces of the die
    build_face(lambda u, v, d: to_world( u,  v,  hs + d), top_val)      # +Z
    build_face(lambda u, v, d: to_world( u, -v, -hs - d), 7 - top_val)  # -Z
    build_face(lambda u, v, d: to_world( u, -hs - d,  v), front_val)    # -Y
    build_face(lambda u, v, d: to_world(-u,  hs + d,  v), 7 - front_val)# +Y
    build_face(lambda u, v, d: to_world( hs + d,  u,  v), right_val)    # +X
    build_face(lambda u, v, d: to_world(-hs - d, -u,  v), 7 - right_val)# -X

add_carved_die(-0.026, -0.012,  14.0, 6, 2, 4)
add_carved_die( 0.024,  0.016, -28.0, 5, 1, 3)
add_carved_die( 0.006, -0.036,  42.0, 3, 6, 2)
'''


def build():
    build_asset(
        out_dir=HERE,
        name="dice_set",
        materials=[
            {"name": "tp_dice_bone", "rgba": [0.88, 0.83, 0.72, 1.0], "roughness": 0.45, "tint": [0.94, 0.90, 0.80]},
            {"name": "tp_dice_pip",  "rgba": [0.16, 0.12, 0.10, 1.0], "roughness": 0.70, "tint": [0.20, 0.16, 0.14]},
        ],
        donor_map={
            "tp_dice_bone": "ceramic_cream",
            "tp_dice_pip":  "iron_forged",
        },
        size_units=12,
        geometry_code=GEOMETRY,
    )


if __name__ == "__main__":
    build()
