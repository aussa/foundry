from pathlib import Path
import json, os, shutil, struct, subprocess


def resolve_distill() -> str:
    env = os.environ.get("DISTILL_BIN")
    if env:
        return env
    local = Path(__file__).resolve().parent / "distillery/build/distill"
    if local.exists():
        return str(local)
    found = shutil.which("distill")
    if found:
        return found
    raise RuntimeError("distill binary not found. Build tools/distillery, add distill to PATH, or set DISTILL_BIN.")


GX_WRAP = {"clamp": 0, "repeat": 1, "mirror": 2}


def strip_tex1(bmd: bytes, donor_map: dict, wrap_map: dict | None = None) -> tuple[bytes, dict]:
    wrap_map = wrap_map or {}
    assert bmd[:4] == b"J3D2", "Expected J3D2 BMD"
    blocks = struct.unpack_from(">I", bmd, 12)[0]
    pos = 0x20
    for _ in range(blocks):
        tag = bmd[pos : pos + 4]
        bsize = struct.unpack_from(">I", bmd, pos + 4)[0]
        if tag != b"TEX1":
            pos += bsize
            continue

        blk = bmd[pos : pos + bsize]
        count = struct.unpack_from(">H", blk, 8)[0]
        hdr_off = struct.unpack_from(">I", blk, 12)[0]
        name_off = struct.unpack_from(">I", blk, 16)[0]
        n_names = struct.unpack_from(">H", blk, name_off)[0]

        names = []
        name_end = name_off
        for i in range(n_names):
            rel = struct.unpack_from(">H", blk, name_off + 4 + i * 4 + 2)[0]
            s = name_off + rel
            e = blk.index(0, s)
            names.append(blk[s:e].decode("ascii", errors="replace"))
            name_end = max(name_end, e + 1)

        recipe_list = []
        for i in range(count):
            tname = names[i] if i < len(names) else f"tex_{i}"
            h = blk[hdr_off + i * 0x20 : hdr_off + (i + 1) * 0x20]
            ws, wt = wrap_map.get(tname, (None, None))
            ws_val = GX_WRAP[ws] if isinstance(ws, str) else (ws if ws is not None else h[6])
            wt_val = GX_WRAP[wt] if isinstance(wt, str) else (wt if wt is not None else h[7])
            entry = {
                "index": i,
                "name": tname,
                "format": h[0],
                "width": struct.unpack_from(">H", h, 2)[0],
                "height": struct.unpack_from(">H", h, 4)[0],
                "wrap_s": ws_val,
                "wrap_t": wt_val,
            }
            if tname in donor_map:
                entry["donor"] = donor_map[tname]
            recipe_list.append(entry)

        name_bytes = blk[name_off:name_end]
        new_hdr_off = 0x20
        new_name_off = new_hdr_off + count * 0x20
        dummy_off = (new_name_off + len(name_bytes) + 31) & ~31
        new_size = dummy_off + 32

        out = bytearray(new_size)
        out[0:4] = b"TEX1"
        struct.pack_into(">IHHI", out, 4, new_size, count, 0, new_hdr_off)
        struct.pack_into(">I", out, 16, new_name_off)
        for i in range(count):
            src_h = blk[hdr_off + i * 0x20 : hdr_off + (i + 1) * 0x20]
            dst = bytearray(src_h)
            dst[0] = 0
            struct.pack_into(">HH", dst, 2, 4, 4)
            dst[6] = recipe_list[i]["wrap_s"]
            dst[7] = recipe_list[i]["wrap_t"]
            dst[8] = dst[9] = 0
            struct.pack_into(">HI", dst, 10, 0, 0)
            dst[24] = 1
            struct.pack_into(">I", dst, 28, dummy_off - (new_hdr_off + i * 0x20))
            out[new_hdr_off + i * 0x20 : new_hdr_off + (i + 1) * 0x20] = dst
        out[new_name_off : new_name_off + len(name_bytes)] = name_bytes

        patched = bytearray(bmd[:pos] + bytes(out) + bmd[pos + bsize :])
        struct.pack_into(">I", patched, 8, len(patched))
        return bytes(patched), {"textures": recipe_list}

    raise ValueError("No TEX1 block found in BMD")


def verify_glb_winding(glb_path: Path) -> None:
    raw = glb_path.read_bytes()
    assert raw[:4] == b"glTF", "Not a GLB"
    jlen = struct.unpack_from("<I", raw, 12)[0]
    gltf = json.loads(raw[20 : 20 + jlen].decode("utf8"))
    bin_off = 28 + jlen
    total_vol6 = 0.0
    total_tris = 0
    for prim in gltf["meshes"][0]["primitives"]:
        acc_p = gltf["accessors"][prim["attributes"]["POSITION"]]
        acc_i = gltf["accessors"][prim["indices"]]
        bv_p = gltf["bufferViews"][acc_p["bufferView"]]
        bv_i = gltf["bufferViews"][acc_i["bufferView"]]
        p_off = bin_off + bv_p["byteOffset"]
        i_off = bin_off + bv_i["byteOffset"]
        verts = [struct.unpack_from("<3f", raw, p_off + k * 12) for k in range(acc_p["count"])]
        idxs = [struct.unpack_from("<H", raw, i_off + k * 2)[0] for k in range(acc_i["count"])]
        for k in range(0, len(idxs), 3):
            a, b, c = verts[idxs[k]], verts[idxs[k + 1]], verts[idxs[k + 2]]
            total_vol6 += (a[0] * (b[1] * c[2] - b[2] * c[1])
                         + a[1] * (b[2] * c[0] - b[0] * c[2])
                         + a[2] * (b[0] * c[1] - b[1] * c[0]))
            total_tris += 1
    if total_tris >= 4 and total_vol6 < -1e-5:
        raise ValueError(f"Inverted winding in {glb_path.name} (total vol={total_vol6/6:.6f})")


def export_bmd(glb_path: Path, bmd_path: Path, recipe_path: Path, size_units: int, donor_map: dict, wrap_map: dict | None = None) -> None:
    verify_glb_winding(glb_path)
    subprocess.run([resolve_distill(), str(glb_path), str(bmd_path)], check=True)
    stripped, recipe = strip_tex1(bmd_path.read_bytes(), donor_map, wrap_map=wrap_map)
    assert stripped[:4] == b"J3D2"
    bmd_path.write_bytes(stripped)
    recipe_path.write_text(json.dumps(recipe, indent=2) + "\n", encoding="utf8")
