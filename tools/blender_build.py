from pathlib import Path
import argparse
import json
import subprocess
import sys

from export_bmd import export_bmd
from preview_glb import make_preview

ROOT = Path(__file__).resolve().parents[1]
BLENDER_CLI = ROOT / "tools/blender-cli/blender-cli"
RENDER_PREVIEW = ROOT / "tools/render_preview.py"
PREVIEW_DIR = ROOT / ".local_preview"

BLENDER_PRELUDE = """
import math
import bpy
import bmesh
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)

def _init_scene(name, materials):
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    for m in materials:
        mat = bpy.data.materials.new(name=m["name"])
        mat.use_nodes = True
        nt = mat.node_tree
        bsdf = nt.nodes.get("Principled BSDF")
        img = bpy.data.images.new(name=m["name"], width=4, height=4, alpha=True)
        img.pixels = list(m["rgba"]) * 16
        img.pack()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = img
        if "tint" in m:
            vcol = nt.nodes.new("ShaderNodeVertexColor")
            vcol.layer_name = "Col"
            mix = nt.nodes.new("ShaderNodeMix")
            mix.data_type = "RGBA"
            mix.blend_type = "MULTIPLY"
            mix.inputs["Factor"].default_value = 1.0
            nt.links.new(tex.outputs["Color"], mix.inputs["A"])
            nt.links.new(vcol.outputs["Color"], mix.inputs["B"])
            nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
        else:
            nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        if m.get("alpha_clip"):
            nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
            mat.alpha_threshold = 0.5
        elif "alpha" in m and m["alpha"] < 1.0:
            bsdf.inputs["Alpha"].default_value = m["alpha"]
        if "ior" in m:
            bsdf.inputs["IOR"].default_value = m["ior"]
        bsdf.inputs["Roughness"].default_value = m.get("roughness", 0.55)
        bsdf.inputs["Metallic"].default_value = m.get("metallic", 0.0)
        obj.data.materials.append(mat)
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    return obj, mesh, bm, uv_layer

def connect_rings(bm, uv_layer, rings, mat_fn, u_fn=None, v_fn=None, flip=False):
    n = len(rings) - 1
    for i in range(n):
        r0, r1 = rings[i], rings[i + 1]
        segs = len(r0)
        mat_idx = mat_fn(i) if callable(mat_fn) else mat_fn
        u_rep = u_fn(i, mat_idx) if callable(u_fn) else (u_fn or 1.0)
        va, vb = v_fn(i, mat_idx) if callable(v_fn) else (i / n, (i + 1) / n)
        for k in range(segs):
            kn = (k + 1) % segs
            verts = (r0[kn], r0[k], r1[k], r1[kn]) if flip else (r0[k], r0[kn], r1[kn], r1[k])
            f = bm.faces.new(verts)
            f.material_index = mat_idx
            f.smooth = True
            u0, u1 = u_rep * k / segs, u_rep * (k + 1) / segs
            f.loops[0][uv_layer].uv = (u0, va)
            f.loops[1][uv_layer].uv = (u1, va)
            f.loops[2][uv_layer].uv = (u1, vb)
            f.loops[3][uv_layer].uv = (u0, vb)

def cap_ring(bm, uv_layer, ring, mat_idx, flip=False, uv=None, uv_scale=2.5):
    f = bm.faces.new(list(reversed(ring)) if flip else ring)
    f.material_index = mat_idx
    if uv is not None:
        for lp in f.loops:
            lp[uv_layer].uv = uv
    else:
        cx = sum(lp.vert.co.x for lp in f.loops) / len(f.loops)
        cy = sum(lp.vert.co.y for lp in f.loops) / len(f.loops)
        for lp in f.loops:
            lp[uv_layer].uv = (0.5 + (lp.vert.co.x - cx) * uv_scale, 0.5 + (lp.vert.co.y - cy) * uv_scale)

def add_box(bm, uv_layer, size, center, mat_idx=0, bevel=0.0, uv_scale=1.0, rot_z=0.0):
    sx, sy, sz = size
    cx, cy, cz = center
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    cz_r, sz_r = math.cos(rot_z), math.sin(rot_z)
    for v in verts:
        lx, ly, lz = v.co.x * sx, v.co.y * sy, v.co.z * sz
        v.co.x = lx * cz_r - ly * sz_r + cx
        v.co.y = lx * sz_r + ly * cz_r + cy
        v.co.z = lz + cz
    all_verts = set(verts)
    if bevel > 0.0:
        edges = [e for e in bm.edges if all(v in all_verts for v in e.verts)]
        res = bmesh.ops.bevel(bm, geom=edges, offset=bevel, segments=1, affect="EDGES")
        all_verts |= set(res["verts"])
    for f in bm.faces:
        if all(v in all_verts for v in f.verts):
            f.material_index = mat_idx
            n = f.normal
            for lp in f.loops:
                p = lp.vert.co
                u, v = (p.x, p.y) if abs(n.z) > 0.5 else ((p.y, p.z) if abs(n.x) > 0.5 else (p.x, p.z))
                lp[uv_layer].uv = (u * uv_scale, v * uv_scale)

def add_lathe(bm, uv_layer, profile, segs=20, mat_fn=0, mat_idx=None, u_fn=1.0, v_fn=None, cap_bot=True, cap_top=True, cap_bot_mat=None, cap_top_mat=None, scale_y=1.0, center=(0.0, 0.0, 0.0)):
    if mat_idx is not None:
        mat_fn = mat_idx
    cx, cy, cz = center
    rings = [
        [bm.verts.new((cx + r * math.cos(2 * math.pi * k / segs), cy + r * scale_y * math.sin(2 * math.pi * k / segs), cz + z)) for k in range(segs)]
        for r, z in profile
    ]
    connect_rings(bm, uv_layer, rings, mat_fn, u_fn=u_fn, v_fn=v_fn)
    if cap_bot:
        m = cap_bot_mat if cap_bot_mat is not None else (mat_fn(0) if callable(mat_fn) else mat_fn)
        cap_ring(bm, uv_layer, rings[0], m, flip=True)
    if cap_top:
        m = cap_top_mat if cap_top_mat is not None else (mat_fn(len(rings) - 2) if callable(mat_fn) else mat_fn)
        cap_ring(bm, uv_layer, rings[-1], m)
    return rings

def add_card(bm, uv_layer, p0, p1, p2, p3, mat_idx):
    verts = [bm.verts.new(p) for p in (p0, p1, p2, p3)]
    f = bm.faces.new(verts)
    f.material_index = mat_idx
    for lp, uv in zip(f.loops, ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0))):
        lp[uv_layer].uv = uv

def add_tube(bm, uv_layer, ctrl_pts, radii, segs=8, samples=12, mat_idx=0, cap_start=True, cap_end=True, flip=False):
    pts = sample_curve(ctrl_pts, samples) if len(ctrl_pts) >= 2 and samples != len(ctrl_pts) else [Vector(p) for p in ctrl_pts]
    n = len(pts)
    if isinstance(radii, (int, float)):
        r_list = [(float(radii), float(radii))] * n
    elif isinstance(radii, tuple) and len(radii) == 2 and isinstance(radii[0], (int, float)):
        r_list = [(float(radii[0]), float(radii[1]))] * n
    else:
        r_list = []
        for i in range(n):
            t = i / max(1, n - 1) * (len(radii) - 1)
            lo = min(int(t), len(radii) - 1)
            hi = min(lo + 1, len(radii) - 1)
            a, b = radii[lo], radii[hi]
            frac = t - lo
            if isinstance(a, (tuple, list)):
                r0 = a[0] * (1.0 - frac) + b[0] * frac
                r1 = a[1] * (1.0 - frac) + b[1] * frac
                r_list.append((float(r0), float(r1)))
            else:
                rv = a * (1.0 - frac) + b * frac
                r_list.append((float(rv), float(rv)))
    rings = []
    prev_side = None
    for i, (p, (rx, ry)) in enumerate(zip(pts, r_list)):
        tang = (pts[1] - pts[0] if i == 0 else (pts[-1] - pts[-2] if i == n - 1 else pts[i + 1] - pts[i - 1])).normalized()
        if prev_side is None:
            ref = Vector((0.0, 0.0, 1.0)) if abs(tang.z) < 0.85 else Vector((0.0, 1.0, 0.0))
            side = tang.cross(ref).normalized()
        else:
            proj = prev_side - tang * prev_side.dot(tang)
            side = proj.normalized() if proj.length > 1e-6 else prev_side
        prev_side = side
        nrm = side.cross(tang).normalized()
        rings.append([
            bm.verts.new(p + nrm * (rx * math.cos(2 * math.pi * k / segs)) + side * (ry * math.sin(2 * math.pi * k / segs)))
            for k in range(segs)
        ])
    connect_rings(bm, uv_layer, rings, mat_idx, flip=flip)
    if cap_start:
        cap_ring(bm, uv_layer, rings[0], mat_idx, flip=not flip)
    if cap_end:
        cap_ring(bm, uv_layer, rings[-1], mat_idx, flip=flip)
    return rings

def add_sphere(bm, uv_layer, center, radius, segs=10, rings=5, scale=(1.0, 1.0, 1.0), rot=None, mat_idx=0):
    c = Vector(center)
    sx, sy, sz = scale
    prof = []
    for i in range(rings):
        phi = -0.5 * math.pi + math.pi * (i + 0.5) / rings
        prof.append((radius * math.cos(phi), radius * math.sin(phi)))
    v_rings = []
    for rad, dz in prof:
        ring = []
        for k in range(segs):
            a = 2 * math.pi * k / segs
            local = Vector((rad * math.cos(a) * sx, rad * math.sin(a) * sy, dz * sz))
            ring.append(bm.verts.new(c + (rot @ local if rot is not None else local)))
        v_rings.append(ring)
    connect_rings(bm, uv_layer, v_rings, mat_idx)
    cap_ring(bm, uv_layer, v_rings[0], mat_idx, flip=True)
    cap_ring(bm, uv_layer, v_rings[-1], mat_idx)
    return v_rings

def add_hollow_lathe(bm, uv_layer, outer_profile, wall_thickness=0.010, floor_z=0.015, segs=18, mat_fn=0, mat_idx=None, u_fn=2.0, open_bottom=False, center=(0.0, 0.0, 0.0)):
    # Generates outer wall + rounded lip + inner wall (down to floor_z, or open-bottom hoop if open_bottom=True)
    if mat_idx is not None:
        mat_fn = mat_idx
    top_r, top_z = outer_profile[-1]
    bot_r, bot_z = outer_profile[0]
    inner_pts = []
    for r, z in reversed(outer_profile):
        if open_bottom or z >= floor_z:
            inner_pts.append((max(0.004, r - wall_thickness), z))
    if not open_bottom and (not inner_pts or inner_pts[-1][1] > floor_z + 0.002):
        inner_pts.append((max(0.004, bot_r - wall_thickness), floor_z))
    full_profile = list(outer_profile) + [(max(0.004, top_r - wall_thickness * 0.5), top_z + wall_thickness * 0.25)] + inner_pts
    if open_bottom:
        full_profile.append(outer_profile[0])
        return add_lathe(bm, uv_layer, full_profile, segs=segs, mat_fn=mat_fn, u_fn=u_fn, cap_bot=False, cap_top=False, center=center)
    return add_lathe(bm, uv_layer, full_profile, segs=segs, mat_fn=mat_fn, u_fn=u_fn, cap_bot=True, cap_top=True, center=center)

def snap_z(verts_or_rings, target_z):
    # Shifts a list of BMVerts or nested list of rings so its exact min_z equals target_z
    flat = []
    for item in verts_or_rings:
        if isinstance(item, (list, tuple)):
            flat.extend(item)
        else:
            flat.append(item)
    if not flat:
        return
    dz = target_z - min(v.co.z for v in flat)
    for v in flat:
        v.co.z += dz

def add_leaf_shell(bm, uv_layer, ang_deg, r_base, z_bot, z_top, flare=0.020, span_deg=90.0, ruffle=0.005, mat_idx=0, nu=5, nv=5):
    a0 = math.radians(ang_deg)
    span = math.radians(span_deg)
    grid = []
    for iv in range(nv + 1):
        tv = iv / nv
        z = z_bot + (z_top - z_bot) * tv
        r_hug = r_base * math.sin(math.pi * (0.14 + 0.78 * tv)) + flare * (tv ** 2.4)
        row = []
        for iu in range(nu + 1):
            tu = iu / nu - 0.5
            a = a0 + tu * span
            edge_curl = 0.008 * (tu * 2.0) ** 2 * tv
            ruf = ruffle * math.sin(tu * math.pi * 4.0) * (tv ** 2)
            r = r_hug + edge_curl + ruf
            row.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z + ruf * 0.5)))
        grid.append(row)
    for iv in range(nv):
        for iu in range(nu):
            f = bm.faces.new((grid[iv][iu], grid[iv][iu + 1], grid[iv + 1][iu + 1], grid[iv + 1][iu]))
            f.material_index = mat_idx
            f.smooth = True
            for lp in f.loops:
                lp[uv_layer].uv = (iu / nu, iv / nv)
    return grid

def settle_spheres(count, r_range, floor_z, wall_r_fn, iters=60, seed=42, spread=0.05, layer_step=0.022, overlap=0.96):
    import random
    rng = random.Random(seed)
    items = []
    for i in range(count):
        r = rng.uniform(r_range[0], r_range[1]) if isinstance(r_range, (tuple, list)) else float(r_range)
        ang = rng.uniform(0.0, 2 * math.pi)
        dist = rng.uniform(0.0, spread)
        z = floor_z + r + (i // max(1, count // 3)) * layer_step + rng.uniform(0.0, 0.008)
        items.append([Vector((dist * math.cos(ang), dist * math.sin(ang), z)), r])
    for _ in range(iters):
        for b in items:
            b[0].z -= 0.0035
        for i in range(len(items)):
            pi, ri = items[i]
            for j in range(i + 1, len(items)):
                pj, rj = items[j]
                dvec = pj - pi
                dist = dvec.length
                min_d = (ri + rj) * overlap
                if 1e-6 < dist < min_d:
                    push = dvec * ((min_d - dist) / (2.0 * dist))
                    pi -= push
                    pj += push
        for b in items:
            p, r = b
            if p.z < floor_z + r:
                p.z = floor_z + r
            r_max = max(0.0, wall_r_fn(p.z) - r)
            horiz = math.hypot(p.x, p.y)
            if horiz > r_max and horiz > 1e-6:
                sc = r_max / horiz
                p.x *= sc
                p.y *= sc
    return items, rng

def sample_curve(ctrl, samples):
    pts = [Vector(p) for p in ctrl]
    out = []
    n = len(pts) - 1
    for s in range(samples):
        u = s / max(1, samples - 1) * n
        i = min(int(u), n - 1)
        t = u - i
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(n, i + 2)]
        t2, t3 = t * t, t * t * t
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    return out

def _export_glb(obj, mesh, bm, out_glb, ground=True, sharp_angle_deg=45.0, subsurf=0, target_tris=None, mat_tints=None):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if sharp_angle_deg is not None:
        thresh = math.radians(sharp_angle_deg)
        for e in bm.edges:
            if len(e.link_faces) == 2:
                f0, f1 = e.link_faces
                if f0.material_index != f1.material_index or e.calc_face_angle(0.0) > thresh:
                    e.smooth = False
    bm.to_mesh(mesh)
    bm.free()

    if ground and mesh.vertices:
        min_z = min(v.co.z for v in mesh.vertices)
        for v in mesh.vertices:
            v.co.z -= min_z
        mesh.update()

    bpy.context.view_layer.objects.active = obj
    if subsurf > 0:
        mod = obj.modifiers.new("Subsurf", "SUBSURF")
        mod.levels = mod.render_levels = subsurf
        bpy.ops.object.modifier_apply(modifier=mod.name)

    if target_tris is not None:
        cur_tris = sum(max(1, len(p.vertices) - 2) for p in obj.data.polygons)
        if cur_tris > target_tris:
            mod = obj.modifiers.new("Decimate", "DECIMATE")
            mod.ratio = target_tris / cur_tris
            mod.delimit = {"UV", "MATERIAL", "SHARP"}
            bpy.ops.object.modifier_apply(modifier=mod.name)

    if sharp_angle_deg is not None:
        mod = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
        mod.keep_sharp = True
        bpy.ops.object.modifier_apply(modifier=mod.name)

    has_tint = bool(mat_tints and any(t is not None for t in mat_tints))
    if has_tint:
        ca = obj.data.color_attributes.new(name="Col", type="BYTE_COLOR", domain="CORNER")
        for poly in obj.data.polygons:
            t = mat_tints[poly.material_index] if poly.material_index < len(mat_tints) else None
            rgba = (t[0], t[1], t[2], t[3] if len(t) > 3 else 1.0) if t is not None else (1.0, 1.0, 1.0, 1.0)
            for li in poly.loop_indices:
                ca.data[li].color = rgba

    bpy.ops.export_scene.gltf(
        filepath=out_glb,
        export_format="GLB",
        export_texcoords=True,
        export_normals=True,
        export_materials="EXPORT",
    )
    result["verts"] = len(obj.data.vertices)
    result["faces"] = len(obj.data.polygons)
"""


def _parse_cli():
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--glb-only", action="store_true")
    p.add_argument("--preview", action="store_true")
    p.add_argument("--game-res", type=Path, default=None)
    args, _ = p.parse_known_args()
    return args


def _write_recipe(recipe_path: Path, materials: list[dict], donor_map: dict[str, list[str | int]]) -> None:
    entries = []
    for idx, m in enumerate(materials):
        entry = {"index": idx, "name": m["name"], "format": 14, "width": 4, "height": 4}
        if m["name"] in donor_map:
            entry["donor"] = donor_map[m["name"]]
        entries.append(entry)
    recipe_path.write_text(json.dumps({"textures": entries}, indent=2) + "\n", encoding="utf8")


def _resolve_donor_map(donor_map: dict) -> dict[str, list[str]]:
    pal_path = ROOT / "tools/palettes.json"
    palettes = json.loads(pal_path.read_text(encoding="utf8")) if pal_path.exists() else {}
    resolved = {}
    for k, v in donor_map.items():
        if isinstance(v, str):
            if v not in palettes:
                raise KeyError(f"Unknown texture preset {v!r} in tools/palettes.json")
            resolved[k] = palettes[v]
        else:
            resolved[k] = v
    return resolved


def build_asset(
    out_dir: Path,
    name: str,
    materials: list[dict],
    donor_map: dict[str, list[str | int] | str],
    size_units: int,
    geometry_code: str,
    ground: bool = True,
    sharp_angle_deg: float | None = 45.0,
    subsurf: int = 0,
    target_tris: int | None = None,
) -> None:
    donor_map = _resolve_donor_map(donor_map)
    cli = _parse_cli()
    glb_path = out_dir / f"{name}.glb"
    bmd_path = out_dir / f"{name}.bmd"
    recipe_path = out_dir / f"{name}.tex.json"

    mat_tints = [m.get("tint") for m in materials]
    wrap_map = {}
    for m in materials:
        if "wrap" in m or "wrap_s" in m or "wrap_t" in m:
            ws = m.get("wrap_s", m.get("wrap", "repeat"))
            wt = m.get("wrap_t", m.get("wrap", "repeat"))
            wrap_map[m["name"]] = (ws, wt)

    script = (
        BLENDER_PRELUDE
        + f"\nobj, mesh, bm, uv_layer = _init_scene({name!r}, {json.dumps(materials)})\n"
        + geometry_code
        + f"\n_export_glb(obj, mesh, bm, {str(glb_path)!r}, ground={ground!r}, sharp_angle_deg={sharp_angle_deg!r}, subsurf={subsurf!r}, target_tris={target_tris!r}, mat_tints={mat_tints!r})\n"
    )
    subprocess.run([str(BLENDER_CLI), "exec", script], check=True)
    _write_recipe(recipe_path, materials, donor_map)

    if not cli.glb_only:
        export_bmd(glb_path, bmd_path, recipe_path, size_units=size_units, donor_map=donor_map, wrap_map=wrap_map)

    if cli.preview:
        prev_glb = PREVIEW_DIR / f"{name}_preview.glb"
        make_preview(glb_path, recipe_path, prev_glb, game_res=cli.game_res)
        subprocess.run([sys.executable, str(RENDER_PREVIEW), str(prev_glb)], check=True)

    print(f"Built {glb_path.name} ({glb_path.stat().st_size} B), {recipe_path.name}")
