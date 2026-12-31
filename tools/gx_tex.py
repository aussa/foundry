from pathlib import Path
import os
import struct
import numpy as np


def resolve_game_res(game_res: Path | str | None = None) -> Path:
    if game_res:
        return Path(game_res)
    env = os.environ.get("GAME_RES") or os.environ.get("TP_GAME_RES")
    if env:
        return Path(env)
    raise RuntimeError("Game resource directory not set. Pass --game-res <path> or set GAME_RES.")


def _rgb565_to_rgb(vals: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    r = (((vals >> 11) & 0x1F) * 255 // 31).astype(np.uint8)
    g = (((vals >> 5) & 0x3F) * 255 // 63).astype(np.uint8)
    b = ((vals & 0x1F) * 255 // 31).astype(np.uint8)
    return r, g, b


def _rgb5a3_to_rgba(vals: np.ndarray) -> np.ndarray:
    out = np.empty(vals.shape + (4,), dtype=np.uint8)
    opaque = (vals & 0x8000) != 0
    r5, g5, b5 = ((vals >> 10) & 0x1F).astype(np.uint16), ((vals >> 5) & 0x1F).astype(np.uint16), (vals & 0x1F).astype(np.uint16)
    a3, r4, g4, b4 = ((vals >> 12) & 0x07).astype(np.uint16), ((vals >> 8) & 0x0F).astype(np.uint16), ((vals >> 4) & 0x0F).astype(np.uint16), (vals & 0x0F).astype(np.uint16)
    out[..., 0] = np.where(opaque, (r5 << 3) | (r5 >> 2), (r4 << 4) | r4).astype(np.uint8)
    out[..., 1] = np.where(opaque, (g5 << 3) | (g5 >> 2), (g4 << 4) | g4).astype(np.uint8)
    out[..., 2] = np.where(opaque, (b5 << 3) | (b5 >> 2), (b4 << 4) | b4).astype(np.uint8)
    out[..., 3] = np.where(opaque, 255, (a3 << 5) | (a3 << 2) | (a3 >> 1)).astype(np.uint8)
    return out


def _decode_palette(pal_fmt: int, pal: bytes) -> np.ndarray:
    n = len(pal) // 2
    rgba = np.zeros((max(n, 256), 4), dtype=np.uint8)
    if n == 0:
        return rgba
    vals = np.frombuffer(pal[: n * 2], dtype=">u2")
    if pal_fmt == 0:
        rgba[:n, :3] = (vals & 0xFF).astype(np.uint8)[:, None]
        rgba[:n, 3] = (vals >> 8).astype(np.uint8)
    elif pal_fmt == 1:
        rgba[:n, 0], rgba[:n, 1], rgba[:n, 2] = _rgb565_to_rgb(vals)
        rgba[:n, 3] = 255
    else:
        rgba[:n] = _rgb5a3_to_rgba(vals)
    return rgba


def _unblock(blocks: np.ndarray, w: int, h: int, bw: int, bh: int) -> np.ndarray:
    ty, tx = blocks.shape[0], blocks.shape[1]
    return blocks.transpose(0, 2, 1, 3, 4).reshape(ty * bh, tx * bw, 4)[:h, :w]


def _pad(data: bytes, need: int) -> bytes:
    return data[:need] if len(data) >= need else data + b"\x00" * (need - len(data))


def _unpack_nibbles(raw: np.ndarray) -> np.ndarray:
    out = np.empty(raw.size * 2, dtype=np.uint8)
    out[0::2], out[1::2] = raw >> 4, raw & 0x0F
    return out


def decode_gx_rgba(fmt: int, w: int, h: int, data: bytes, pal_fmt: int = 0, pal: bytes = b"") -> np.ndarray:
    if w <= 0 or h <= 0:
        return np.zeros((1, 1, 4), dtype=np.uint8)

    if fmt in (0, 8):
        tx, ty = (w + 7) // 8, (h + 7) // 8
        nib = _unpack_nibbles(np.frombuffer(_pad(data, tx * ty * 32), dtype=np.uint8)).reshape(ty, tx, 8, 8)
        if fmt == 8:
            return _unblock(_decode_palette(pal_fmt, pal)[nib], w, h, 8, 8)
        rgba = np.full((ty, tx, 8, 8, 4), 255, dtype=np.uint8)
        rgba[..., :3] = (nib * 17)[..., None]
        return _unblock(rgba, w, h, 8, 8)

    if fmt in (1, 2, 9):
        tx, ty = (w + 7) // 8, (h + 3) // 4
        raw = np.frombuffer(_pad(data, tx * ty * 32), dtype=np.uint8).reshape(ty, tx, 4, 8)
        if fmt == 9:
            return _unblock(_decode_palette(pal_fmt, pal)[raw], w, h, 8, 4)
        rgba = np.full((ty, tx, 4, 8, 4), 255, dtype=np.uint8)
        if fmt == 1:
            rgba[..., :3] = raw[..., None]
        else:
            rgba[..., :3] = ((raw & 0x0F) * 17).astype(np.uint8)[..., None]
            rgba[..., 3] = ((raw >> 4) * 17).astype(np.uint8)
        return _unblock(rgba, w, h, 8, 4)

    if fmt in (3, 4, 5):
        tx, ty = (w + 3) // 4, (h + 3) // 4
        if fmt == 3:
            raw = np.frombuffer(_pad(data, tx * ty * 32), dtype=np.uint8).reshape(ty, tx, 4, 4, 2)
            rgba = np.empty((ty, tx, 4, 4, 4), dtype=np.uint8)
            rgba[..., :3], rgba[..., 3] = raw[..., 1:2], raw[..., 0]
            return _unblock(rgba, w, h, 4, 4)
        vals = np.frombuffer(_pad(data, tx * ty * 32), dtype=">u2").reshape(ty, tx, 4, 4)
        if fmt == 5:
            return _unblock(_rgb5a3_to_rgba(vals), w, h, 4, 4)
        rgba = np.full((ty, tx, 4, 4, 4), 255, dtype=np.uint8)
        rgba[..., 0], rgba[..., 1], rgba[..., 2] = _rgb565_to_rgb(vals)
        return _unblock(rgba, w, h, 4, 4)

    if fmt == 6:
        tx, ty = (w + 3) // 4, (h + 3) // 4
        raw = np.frombuffer(_pad(data, tx * ty * 64), dtype=np.uint8).reshape(ty, tx, 2, 16, 2)
        ar, gb = raw[:, :, 0].reshape(ty, tx, 4, 4, 2), raw[:, :, 1].reshape(ty, tx, 4, 4, 2)
        rgba = np.empty((ty, tx, 4, 4, 4), dtype=np.uint8)
        rgba[..., 0], rgba[..., 1], rgba[..., 2], rgba[..., 3] = ar[..., 1], gb[..., 0], gb[..., 1], ar[..., 0]
        return _unblock(rgba, w, h, 4, 4)

    if fmt == 14:
        tx, ty = (w + 7) // 8, (h + 7) // 8
        nblk = tx * ty * 4
        raw = np.frombuffer(_pad(data, nblk * 8), dtype=np.uint8).reshape(nblk, 8)
        c0 = (raw[:, 0].astype(np.uint16) << 8) | raw[:, 1]
        c1 = (raw[:, 2].astype(np.uint16) << 8) | raw[:, 3]
        r0, g0, b0 = (x.astype(np.int32) for x in _rgb565_to_rgb(c0))
        r1, g1, b1 = (x.astype(np.int32) for x in _rgb565_to_rgb(c1))
        gt = c0 > c1
        pal4 = np.zeros((nblk, 4, 4), dtype=np.uint8)
        pal4[:, 0, :3], pal4[:, 0, 3] = np.stack([r0, g0, b0], axis=-1), 255
        pal4[:, 1, :3], pal4[:, 1, 3] = np.stack([r1, g1, b1], axis=-1), 255
        pal4[:, 2, 0] = np.where(gt, (2 * r0 + r1) // 3, (r0 + r1) // 2)
        pal4[:, 2, 1] = np.where(gt, (2 * g0 + g1) // 3, (g0 + g1) // 2)
        pal4[:, 2, 2] = np.where(gt, (2 * b0 + b1) // 3, (b0 + b1) // 2)
        pal4[:, 2, 3] = 255
        pal4[:, 3, 0] = np.where(gt, (r0 + 2 * r1) // 3, 0)
        pal4[:, 3, 1] = np.where(gt, (g0 + 2 * g1) // 3, 0)
        pal4[:, 3, 2] = np.where(gt, (b0 + 2 * b1) // 3, 0)
        pal4[:, 3, 3] = np.where(gt, 255, 0)
        bits = raw[:, 4:8]
        idx = np.stack([(bits >> 6) & 3, (bits >> 4) & 3, (bits >> 2) & 3, bits & 3], axis=-1)
        sub = pal4[np.arange(nblk)[:, None, None], idx]
        return sub.reshape(ty, tx, 2, 2, 4, 4, 4).transpose(0, 2, 4, 1, 3, 5, 6).reshape(ty * 8, tx * 8, 4)[:h, :w]

    return np.zeros((h, w, 4), dtype=np.uint8)


GX_BLOCKS = {
    0: (8, 8, 32), 1: (8, 4, 32), 2: (8, 4, 32), 3: (4, 4, 32), 4: (4, 4, 32),
    5: (4, 4, 32), 6: (4, 4, 64), 8: (8, 8, 32), 9: (8, 4, 32), 14: (8, 8, 32),
}


def _first_level_size(fmt: int, w: int, h: int) -> int:
    bw, bh, size = GX_BLOCKS.get(fmt, (1, 1, 0))
    return ((w + bw - 1) // bw) * ((h + bh - 1) // bh) * size


def iter_crar_files(arc_path: Path):
    b = arc_path.read_bytes()
    if len(b) < 64 or b[:4] != b"CRAR":
        return
    start = 32 + struct.unpack_from("<I", b, 12)[0]
    count = struct.unpack_from("<I", b, 40)[0]
    t_at = 32 + struct.unpack_from("<I", b, 44)[0]
    n_at = 32 + struct.unpack_from("<I", b, 52)[0]
    if count > 4096 or t_at + 20 * count > len(b):
        return

    for i in range(count):
        at = t_at + 20 * i
        noff = n_at + struct.unpack_from("<H", b, at + 4)[0]
        if noff >= len(b):
            continue
        end = b.find(0, noff)
        if end < 0:
            continue
        member = b[noff:end].decode("ascii", errors="ignore")
        mpos = start + struct.unpack_from("<I", b, at + 8)[0]
        msize = struct.unpack_from("<I", b, at + 12)[0]
        yield member, b[mpos : mpos + msize] if mpos + msize <= len(b) else b""


def iter_crar_textures(arc_path: Path):
    for member, bmd in iter_crar_files(arc_path):
        if not member.lower().endswith((".bmd", ".bdl")) or len(bmd) < 0x20:
            continue
        if bmd[:4] not in (b"J3D2", b"2D3J"):
            continue
        e = "<" if bmd[:4] == b"2D3J" else ">"
        blks = struct.unpack_from(e + "I", bmd, 12)[0]
        pos = 0x20
        for _ in range(blks):
            if pos + 8 > len(bmd):
                break
            tag = bmd[pos : pos + 4]
            bs = struct.unpack_from(e + "I", bmd, pos + 4)[0]
            if bs < 8 or pos + bs > len(bmd):
                break
            if tag in (b"TEX1", b"1XET"):
                blk = bmd[pos : pos + bs]
                tc = struct.unpack_from(e + "H", blk, 8)[0]
                ho = struct.unpack_from(e + "I", blk, 12)[0]
                no = struct.unpack_from(e + "I", blk, 16)[0]
                if no + 4 > bs or ho + tc * 0x20 > bs:
                    break
                nn = struct.unpack_from(e + "H", blk, no)[0]
                for k in range(min(tc, nn)):
                    r = struct.unpack_from(e + "H", blk, no + 4 + k * 4 + 2)[0]
                    s = no + r
                    e_s = blk.find(0, s)
                    if e_s < 0:
                        continue
                    tname = blk[s:e_s].decode("ascii", errors="ignore")
                    h_at = ho + k * 0x20
                    hdr = blk[h_at : h_at + 0x20]
                    fmt, pal_fmt = hdr[0], hdr[9]
                    w, ht, pal_cnt = struct.unpack_from(e + "H", hdr, 2)[0], struct.unpack_from(e + "H", hdr, 4)[0], struct.unpack_from(e + "H", hdr, 10)[0]
                    pal_off = h_at + struct.unpack_from(e + "I", hdr, 12)[0]
                    d_off = h_at + struct.unpack_from(e + "I", hdr, 28)[0]
                    pal = blk[pal_off : pal_off + pal_cnt * 2] if (fmt in (8, 9) and pal_cnt > 0 and pal_off < bs) else b""
                    data_at = ho + tc * 0x20
                    has_pixels = d_off >= data_at and 0 < _first_level_size(fmt, w, ht) <= bs - d_off
                    if fmt in (8, 9):
                        has_pixels = has_pixels and pal_off >= data_at and 0 < pal_cnt * 2 <= bs - pal_off
                    yield member, tname, fmt, w, ht, blk[d_off:bs] if d_off < bs else b"", pal_fmt, pal, k, has_pixels
            pos += bs


def resolve_arc(arc_rel: str, game_res: Path | None = None) -> Path:
    base = resolve_game_res(game_res)
    rel = arc_rel.lstrip("/")
    if rel.startswith("res/"):
        rel = rel[4:]
    return base / rel


def extract_texture_rgba(arc_rel: str, member: str, tex_name: str, index: int | None = None, game_res: Path | None = None) -> np.ndarray:
    for m, tn, fmt, w, h, data, pal_fmt, pal, k, _ in iter_crar_textures(resolve_arc(arc_rel, game_res)):
        if m.lower() == member.lower() and tn == tex_name and index in (None, k):
            return decode_gx_rgba(fmt, w, h, data, pal_fmt, pal)
    at = "" if index is None else f" at index {index}"
    raise KeyError(f"Texture {tex_name} not found{at} in {arc_rel}/{member}")
