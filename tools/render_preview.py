from pathlib import Path
import argparse
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BLENDER_CLI = ROOT / "tools/blender-cli/blender-cli"
PREVIEW_DIR = ROOT / ".local_preview"

RENDER_SCRIPT = """
import bpy
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=IN_GLB)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
center = (mn + mx) * 0.5
radius = max((mx - mn).length * 0.5, 0.05)

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = RES
scene.render.resolution_y = RES
world = bpy.data.worlds.new("W")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs[0].default_value = (0.14, 0.14, 0.16, 1.0)
bg.inputs[1].default_value = 0.8

cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
scene.collection.objects.link(cam)
scene.camera = cam
cam.location = center + Vector((1.7, -2.0, 0.9)) * radius
cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()

for offset, energy in (((3.0, -3.5, 4.0), 40), ((-3.5, -2.0, 2.5), 18), ((0.0, 3.5, 3.0), 22)):
    ld = bpy.data.lights.new("L", type="AREA")
    ld.energy = energy * (radius / 0.25) ** 2
    ld.size = radius * 2.5
    lo = bpy.data.objects.new("L", ld)
    scene.collection.objects.link(lo)
    lo.location = center + Vector(offset) * radius
    lo.rotation_euler = (center - lo.location).to_track_quat("-Z", "Y").to_euler()

scene.render.filepath = OUT_PNG
bpy.ops.render.render(write_still=True)
result["rendered"] = OUT_PNG
"""


def main():
    p = argparse.ArgumentParser()
    p.add_argument("glb", type=Path)
    p.add_argument("--out", type=Path, default=None)
    p.add_argument("--res", type=int, default=768)
    args = p.parse_args()

    out_png = args.out or (PREVIEW_DIR / f"{args.glb.stem}_render.png")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    script = f"IN_GLB = {str(args.glb.resolve())!r}\nOUT_PNG = {str(out_png.resolve())!r}\nRES = {args.res}\n" + RENDER_SCRIPT
    subprocess.run([str(BLENDER_CLI), "exec", script], check=True)


if __name__ == "__main__":
    main()
