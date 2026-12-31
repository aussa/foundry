from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from mesh import PrimBuilder, write_glb
from export_bmd import export_bmd


def build():
    materials = [
        ("tp_apple_skin", (176, 36, 32), 0.45),
        ("tp_apple_stem", (92, 62, 38), 0.85),
        ("tp_apple_leaf", (64, 128, 52), 0.70),
    ]

    body = PrimBuilder(0)
    body.add_lathe([
        (0.002, 0.014), (0.018, 0.004), (0.044, 0.000), (0.072, 0.018),
        (0.092, 0.052), (0.098, 0.092), (0.092, 0.132), (0.072, 0.162),
        (0.040, 0.174), (0.016, 0.164), (0.002, 0.148),
    ], segs=24)

    stem = PrimBuilder(1)
    stem.add_lathe([
        (0.005, 0.146), (0.006, 0.172), (0.008, 0.204), (0.004, 0.214),
    ], segs=8)

    leaf = PrimBuilder(2)
    leaf.add_quad(
        (0.006, 0.184, 0.000),
        (0.036, 0.204, 0.018),
        (0.068, 0.210, 0.000),
        (0.036, 0.204, -0.018),
        (0.0, 1.0, 0.0),
    )

    glb_path = HERE / "apple.glb"
    bmd_path = HERE / "apple.bmd"
    recipe_path = HERE / "apple.tex.json"

    write_glb(glb_path, "apple", materials, [body, stem, leaf])
    export_bmd(glb_path, bmd_path, recipe_path, size_units=18, donor_map={
        "tp_apple_skin": ["/res/Object/Npc_ks.arc", "saru_bara.bmd", "saru_bara"],
        "tp_apple_stem": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_wood03"],
        "tp_apple_leaf": ["/res/Stage/R_SP01/R04_00.arc", "model.bmd", "H_Leaf"],
    })
    print(f"Built {glb_path.name} ({glb_path.stat().st_size} B), {bmd_path.name} ({bmd_path.stat().st_size} B), {recipe_path.name}")


if __name__ == "__main__":
    build()
