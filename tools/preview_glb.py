from pathlib import Path
import argparse
import io
import json
import struct
from PIL import Image

from gx_tex import extract_texture_rgba


def make_preview(glb_path: Path, recipe_path: Path, out_glb: Path, game_res: Path | None = None) -> None:
    raw = glb_path.read_bytes()
    assert raw[:4] == b"glTF"
    jlen = struct.unpack_from("<I", raw, 12)[0]
    gltf = json.loads(raw[20 : 20 + jlen].decode("utf8"))
    blen = struct.unpack_from("<I", raw, 20 + jlen)[0]
    bin_data = bytearray(raw[28 + jlen : 28 + jlen + blen])
    recipe = {t["name"]: t["donor"] for t in json.loads(recipe_path.read_text())["textures"] if "donor" in t}

    for img in gltf.get("images", []):
        name = img.get("name")
        if name not in recipe:
            continue
        arc, member, tname = recipe[name]
        rgba = extract_texture_rgba(arc, member, tname, game_res=game_res)
        buf = io.BytesIO()
        Image.fromarray(rgba, mode="RGBA").save(buf, format="PNG")
        png_bytes = buf.getvalue()
        off = len(bin_data)
        bin_data.extend(png_bytes)
        bin_data.extend(b"\x00" * ((4 - len(bin_data) % 4) % 4))
        bv = gltf["bufferViews"][img["bufferView"]]
        bv["byteOffset"] = off
        bv["byteLength"] = len(png_bytes)

    gltf["buffers"][0]["byteLength"] = len(bin_data)
    json_b = json.dumps(gltf, separators=(",", ":")).encode("utf8")
    json_b += b" " * ((4 - len(json_b) % 4) % 4)
    total = 12 + 8 + len(json_b) + 8 + len(bin_data)
    out = struct.pack("<4sII", b"glTF", 2, total)
    out += struct.pack("<I4s", len(json_b), b"JSON") + json_b
    out += struct.pack("<I4s", len(bin_data), b"BIN\x00") + bytes(bin_data)
    out_glb.parent.mkdir(parents=True, exist_ok=True)
    out_glb.write_bytes(out)
    print(f"Wrote {out_glb} ({len(out)} B)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("glb", type=Path)
    p.add_argument("--game-res", type=Path, default=None)
    args = p.parse_args()
    root = Path(__file__).resolve().parents[1]
    make_preview(args.glb, args.glb.with_suffix(".tex.json"), root / ".local_preview" / f"{args.glb.stem}_preview.glb", game_res=args.game_res)
