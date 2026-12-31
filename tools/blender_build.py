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
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        if m.get("alpha_clip"):
            nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
            mat.alpha_threshold = 0.5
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

def add_box(bm, uv_layer, size, center, mat_idx=0, bevel=0.0, uv_scale=1.0):
    sx, sy, sz = size
    cx, cy, cz = center
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        v.co.x = v.co.x * sx + cx
        v.co.y = v.co.y * sy + cy
        v.co.z = v.co.z * sz + cz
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

def add_lathe(bm, uv_layer, profile, segs=20, mat_fn=0, u_fn=1.0, v_fn=None, cap_bot=True, cap_top=True, cap_bot_mat=None, cap_top_mat=None, scale_y=1.0):
    rings = [
        [bm.verts.new((r * math.cos(2 * math.pi * k / segs), r * scale_y * math.sin(2 * math.pi * k / segs), z)) for k in range(segs)]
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

def _export_glb(obj, mesh, bm, out_glb, ground=True, sharp_angle_deg=45.0, subsurf=0, target_tris=None):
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


def build_asset(
    out_dir: Path,
    name: str,
    materials: list[dict],
    donor_map: dict[str, list[str | int]],
    size_units: int,
    geometry_code: str,
    ground: bool = True,
    sharp_angle_deg: float | None = 45.0,
    subsurf: int = 0,
    target_tris: int | None = None,
) -> None:
    cli = _parse_cli()
    glb_path = out_dir / f"{name}.glb"
    bmd_path = out_dir / f"{name}.bmd"
    recipe_path = out_dir / f"{name}.tex.json"

    script = (
        BLENDER_PRELUDE
        + f"\nobj, mesh, bm, uv_layer = _init_scene({name!r}, {json.dumps(materials)})\n"
        + geometry_code
        + f"\n_export_glb(obj, mesh, bm, {str(glb_path)!r}, ground={ground!r}, sharp_angle_deg={sharp_angle_deg!r}, subsurf={subsurf!r}, target_tris={target_tris!r})\n"
    )
    subprocess.run([str(BLENDER_CLI), "exec", script], check=True)
    _write_recipe(recipe_path, materials, donor_map)

    if not cli.glb_only:
        export_bmd(glb_path, bmd_path, recipe_path, size_units=size_units, donor_map=donor_map)

    if cli.preview:
        prev_glb = PREVIEW_DIR / f"{name}_preview.glb"
        make_preview(glb_path, recipe_path, prev_glb, game_res=cli.game_res)
        subprocess.run([sys.executable, str(RENDER_PREVIEW), str(prev_glb)], check=True)

    print(f"Built {glb_path.name} ({glb_path.stat().st_size} B), {recipe_path.name}")
