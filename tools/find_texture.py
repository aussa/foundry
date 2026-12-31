from pathlib import Path
import argparse
import csv
import math
import re
from PIL import Image, ImageDraw

from gx_tex import extract_texture_rgba

ROOT = Path(__file__).resolve().parents[1]
INDEX_CSV = ROOT / "texture-index.csv"
PREVIEW_DIR = ROOT / ".local_preview"

NAMED_COLORS = {
    "red": (190, 40, 40),
    "green": (50, 150, 50),
    "blue": (45, 90, 190),
    "yellow": (220, 195, 50),
    "orange": (215, 115, 35),
    "brown": (125, 80, 45),
    "tan": (185, 155, 115),
    "beige": (195, 175, 140),
    "purple": (130, 55, 155),
    "pink": (210, 120, 145),
    "cyan": (60, 175, 195),
    "white": (235, 235, 235),
    "gray": (128, 128, 128),
    "grey": (128, 128, 128),
    "black": (25, 25, 25),
}


def parse_color(spec: str) -> tuple[int, int, int]:
    s = spec.strip().lower()
    if s in NAMED_COLORS:
        return NAMED_COLORS[s]
    if s.startswith("#") and len(s) == 7:
        return int(s[1:3], 16), int(s[3:5], 16), int(s[5:7], 16)
    parts = [int(x) for x in s.split(",")]
    if len(parts) == 3:
        return parts[0], parts[1], parts[2]
    raise ValueError(f"Unknown color: {spec}")


def _soft_score(row: dict, args, target_rgb) -> float:
    score = 0.0
    if args.category and row["category"] == args.category:
        score += 3.0
    if args.surface and row.get("surface") == args.surface:
        score += 2.0
    if args.pattern and row.get("pattern") == args.pattern:
        score += 2.5
    if args.tag and args.tag.lower() in row.get("tags", "").lower().split("|"):
        score += 2.5
    if args.tileable and row.get("tileable") == "1":
        score += 1.5
    if target_rgb:
        r, g, b = int(row["avg_r"]), int(row["avg_g"]), int(row["avg_b"])
        dist = math.sqrt((r - target_rgb[0]) ** 2 + (g - target_rgb[1]) ** 2 + (b - target_rgb[2]) ** 2)
        score += max(0.0, 3.0 * (1.0 - dist / 220.0))
    cvar = float(row["color_var"])
    score += max(0.0, 1.0 - cvar / 60.0)
    if min(int(row["width"]), int(row["height"])) >= 64:
        score += 0.5
    return score


def query_index(args) -> list[dict]:
    target_rgb = parse_color(args.color) if args.color else None
    name_re = re.compile(args.name, re.IGNORECASE) if args.name else None

    exact, pool = [], []
    seen = set()
    with INDEX_CSV.open(newline="", encoding="utf8") as f:
        for row in csv.DictReader(f):
            if args.no_atlas and row["is_atlas"] == "1":
                continue
            if args.alpha and row["has_alpha"] != "1":
                continue
            if args.no_alpha and row["has_alpha"] != "0":
                continue
            w, h = int(row["width"]), int(row["height"])
            if args.min_size and min(w, h) < args.min_size:
                continue
            cvar = float(row["color_var"])
            if args.max_var is not None and cvar > args.max_var:
                continue
            if name_re and not name_re.search(f"{row['tex_name']} {row['bmd']} {row['archive']}"):
                continue

            r, g, b = int(row["avg_r"]), int(row["avg_g"]), int(row["avg_b"])
            key = (row["tex_name"], w, h, r, g, b)
            if not args.no_dedupe:
                if key in seen:
                    continue
                seen.add(key)

            row["_key"] = key
            row["_soft"] = _soft_score(row, args, target_rgb)
            row["_dist"] = (
                math.sqrt((r - target_rgb[0]) ** 2 + (g - target_rgb[1]) ** 2 + (b - target_rgb[2]) ** 2)
                if target_rgb
                else cvar
            )
            pool.append(row)

            if args.category and row["category"] != args.category:
                continue
            if args.surface and row.get("surface") != args.surface:
                continue
            if args.pattern and row.get("pattern") != args.pattern:
                continue
            if args.tag and args.tag.lower() not in row.get("tags", "").lower().split("|"):
                continue
            if args.tileable and row.get("tileable") != "1":
                continue
            exact.append(row)

    exact.sort(key=lambda x: (x["_dist"], float(x["color_var"])))
    if args.strict:
        for r in exact:
            r["_mode"] = "exact"
        return exact[: args.limit]

    half = max(1, args.limit // 2)
    top_exact = exact[:half]
    used = {r["_key"] for r in top_exact}
    for r in top_exact:
        r["_mode"] = "exact"

    pool.sort(key=lambda x: (-x["_soft"], x["_dist"]))
    top_soft = [r for r in pool if r["_key"] not in used][: args.limit - len(top_exact)]
    for r in top_soft:
        r["_mode"] = "ranked"
    return top_exact + top_soft


def _checkerboard(w: int, h: int, sq: int = 8) -> Image.Image:
    bg = Image.new("RGBA", (w, h), (60, 60, 60, 255))
    draw = ImageDraw.Draw(bg)
    for y in range(0, h, sq):
        for x in range(0, w, sq):
            if ((x // sq) + (y // sq)) % 2:
                draw.rectangle([x, y, x + sq - 1, y + sq - 1], fill=(90, 90, 90, 255))
    return bg


def render_contact_sheet(rows: list[dict], out_path: Path, thumb: int = 128, cols: int = 5, game_res: Path | None = None) -> Path:
    cols = min(cols, len(rows))
    nrows = math.ceil(len(rows) / cols)
    pad, label_h = 10, 56
    cell_w, cell_h = thumb + pad * 2, thumb + label_h + pad * 2
    sheet = Image.new("RGB", (cols * cell_w, nrows * cell_h), (24, 24, 28))
    draw = ImageDraw.Draw(sheet)

    for idx, row in enumerate(rows):
        cx, cy = (idx % cols) * cell_w + pad, (idx // cols) * cell_h + pad
        try:
            rgba = extract_texture_rgba(row["archive"], row["bmd"], row["tex_name"], game_res=game_res)
            img = Image.fromarray(rgba, mode="RGBA")
            img.thumbnail((thumb, thumb), Image.Resampling.NEAREST)
            bg = _checkerboard(thumb, thumb)
            bg.alpha_composite(img, ((thumb - img.width) // 2, (thumb - img.height) // 2))
            sheet.paste(bg.convert("RGB"), (cx, cy))
        except Exception:
            draw.rectangle([cx, cy, cx + thumb, cy + thumb], fill=(80, 20, 20))

        tag = "E" if row.get("_mode") == "exact" else "R"
        arc_short = Path(row["archive"]).name[:20]
        surf_pat = f"{row.get('surface', '')}/{row.get('pattern', '')}".strip("/")[:20]
        draw.text((cx, cy + thumb + 2), f"#{idx + 1}[{tag}] {row['tex_name'][:17]}", fill=(240, 240, 240))
        draw.text((cx, cy + thumb + 15), f"{row['width']}x{row['height']} v={row['color_var']} {row['category']}", fill=(170, 210, 170))
        draw.text((cx, cy + thumb + 28), surf_pat or arc_short, fill=(210, 190, 140))
        draw.text((cx, cy + thumb + 41), arc_short, fill=(150, 150, 170))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)
    return out_path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--category", choices=["wood", "stone", "metal", "cloth", "foliage", "food", "water", "roof", "plaster", "other"])
    p.add_argument("--color")
    p.add_argument("--surface")
    p.add_argument("--pattern")
    p.add_argument("--tag")
    p.add_argument("--tileable", action="store_true")
    p.add_argument("--name")
    p.add_argument("--no-atlas", action="store_true")
    p.add_argument("--alpha", action="store_true")
    p.add_argument("--no-alpha", action="store_true")
    p.add_argument("--min-size", type=int, default=0)
    p.add_argument("--max-var", type=float, default=None)
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--strict", action="store_true")
    p.add_argument("--no-dedupe", action="store_true")
    p.add_argument("--sheet", nargs="?", const="auto")
    p.add_argument("--game-res", type=Path, default=None)
    args = p.parse_args()

    rows = query_index(args)
    if not rows:
        print("No matches.")
        return

    print(f"{'#':>2} {'m':<1} {'tex_name':<22} {'size':<9} {'color':<7} {'cat':<8} {'surface':<9} {'pattern':<10} {'tags':<24} {'archive'}")
    for i, r in enumerate(rows, 1):
        m = "E" if r.get("_mode") == "exact" else "R"
        print(
            f"{i:>2} {m:<1} {r['tex_name']:<22} {r['width']}x{r['height']:<4} {r.get('color',''):<7} {r['category']:<8} "
            f"{r.get('surface',''):<9} {r.get('pattern',''):<10} {r.get('tags',''):<24} {Path(r['archive']).name}::{r['bmd']}"
        )

    if args.sheet:
        if args.sheet == "auto":
            slug = "_".join(filter(None, [args.category, args.color, args.surface, args.pattern, args.tag])) or "matches"
            out_path = PREVIEW_DIR / f"sheet_{re.sub(r'[^a-z0-9_-]+', '_', slug.lower())}.png"
        else:
            out_path = Path(args.sheet)
            if not out_path.is_absolute():
                out_path = PREVIEW_DIR / out_path
        print(f"\nSaved {render_contact_sheet(rows, out_path, game_res=args.game_res)}")


if __name__ == "__main__":
    main()
