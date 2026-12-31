from pathlib import Path
import json, math, struct, zlib


def make_png_4x4(rgb) -> bytes:
    w, h = 4, 4
    rgba = bytes((*rgb, 255)) * (w * h)
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw.extend(rgba[y * w * 4 : (y + 1) * w * 4])
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")


class PrimBuilder:
    def __init__(self, mat_index: int):
        self.mat = mat_index
        self.pos, self.nrm, self.uv, self.idx = [], [], [], []

    def add_quad(self, p0, p1, p2, p3, n, uv0=(0, 0), uv1=(1, 0), uv2=(1, 1), uv3=(0, 1)):
        base = len(self.pos)
        self.pos.extend([p0, p1, p2, p3])
        self.nrm.extend([n, n, n, n])
        self.uv.extend([uv0, uv1, uv2, uv3])
        self.idx.extend([base, base + 1, base + 2, base, base + 2, base + 3])

    def add_lathe(self, profile, segs: int = 24):
        rings = len(profile)
        base = len(self.pos)
        for j, (r, y) in enumerate(profile):
            v = j / max(1, rings - 1)
            r0, y0 = profile[max(0, j - 1)]
            r1, y1 = profile[min(rings - 1, j + 1)]
            dr, dy = r1 - r0, y1 - y0
            nr, ny = dy, -dr
            ln = math.hypot(nr, ny) or 1.0
            nr, ny = nr / ln, ny / ln
            for i in range(segs + 1):
                u = i / segs
                a = u * 2.0 * math.pi
                c, s = math.cos(a), math.sin(a)
                self.pos.append((c * r, y, s * r))
                self.nrm.append((c * nr, ny, s * nr))
                self.uv.append((u, v))
        stride = segs + 1
        for j in range(rings - 1):
            for i in range(segs):
                a = base + j * stride + i
                b = a + 1
                c = a + stride + 1
                d = a + stride
                self.idx.extend([a, c, b, a, d, c])


def write_glb(path: Path, name: str, materials: list, prims: list) -> None:
    bin_buf = bytearray()
    views, accessors, images, textures, mats, mesh_prims = [], [], [], [], [], []

    def append_view(data: bytes, target=None) -> int:
        off = len(bin_buf)
        bin_buf.extend(data)
        pad = (4 - len(bin_buf) % 4) % 4
        bin_buf.extend(b"\x00" * pad)
        v = {"buffer": 0, "byteOffset": off, "byteLength": len(data)}
        if target is not None:
            v["target"] = target
        views.append(v)
        return len(views) - 1

    for idx, (tex_name, rgb, rough) in enumerate(materials):
        png = make_png_4x4(rgb)
        bv = append_view(png)
        images.append({"name": tex_name, "mimeType": "image/png", "bufferView": bv})
        textures.append({"name": tex_name, "source": idx})
        mats.append({
            "name": tex_name,
            "pbrMetallicRoughness": {
                "baseColorTexture": {"index": idx},
                "metallicFactor": 0.0,
                "roughnessFactor": rough,
            },
        })

    for p in prims:
        if not p.idx:
            continue
        pos_b = b"".join(struct.pack("<3f", *v) for v in p.pos)
        nrm_b = b"".join(struct.pack("<3f", *v) for v in p.nrm)
        uv_b = b"".join(struct.pack("<2f", *v) for v in p.uv)
        idx_b = b"".join(struct.pack("<H", i) for i in p.idx)

        bv_p = append_view(pos_b, 34962)
        bv_n = append_view(nrm_b, 34962)
        bv_u = append_view(uv_b, 34962)
        bv_i = append_view(idx_b, 34963)

        mins = [min(v[k] for v in p.pos) for k in range(3)]
        maxs = [max(v[k] for v in p.pos) for k in range(3)]
        a_p = len(accessors); accessors.append({"bufferView": bv_p, "componentType": 5126, "count": len(p.pos), "type": "VEC3", "min": mins, "max": maxs})
        a_n = len(accessors); accessors.append({"bufferView": bv_n, "componentType": 5126, "count": len(p.nrm), "type": "VEC3"})
        a_u = len(accessors); accessors.append({"bufferView": bv_u, "componentType": 5126, "count": len(p.uv), "type": "VEC2"})
        a_i = len(accessors); accessors.append({"bufferView": bv_i, "componentType": 5123, "count": len(p.idx), "type": "SCALAR"})
        mesh_prims.append({"attributes": {"POSITION": a_p, "NORMAL": a_n, "TEXCOORD_0": a_u}, "indices": a_i, "material": p.mat})

    gltf = {
        "asset": {"version": "2.0", "generator": "foundry"},
        "scene": 0,
        "scenes": [{"name": name, "nodes": [0]}],
        "nodes": [{"name": name, "mesh": 0}],
        "materials": mats,
        "textures": textures,
        "images": images,
        "meshes": [{"name": name, "primitives": mesh_prims}],
        "buffers": [{"byteLength": len(bin_buf)}],
        "bufferViews": views,
        "accessors": accessors,
    }
    json_b = json.dumps(gltf, separators=(",", ":")).encode("utf8")
    json_b += b" " * ((4 - len(json_b) % 4) % 4)
    total = 12 + 8 + len(json_b) + 8 + len(bin_buf)
    glb = struct.pack("<4sII", b"glTF", 2, total)
    glb += struct.pack("<I4s", len(json_b), b"JSON") + json_b
    glb += struct.pack("<I4s", len(bin_buf), b"BIN\x00") + bytes(bin_buf)
    path.write_bytes(glb)
