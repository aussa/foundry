from pathlib import Path
import argparse
import json
import sys

from gx_tex import decode_gx_rgba, iter_crar_files, iter_crar_textures, resolve_arc

ROOT = Path(__file__).resolve().parents[1]


def is_donor(donor) -> bool:
    return (
        isinstance(donor, list)
        and len(donor) in (3, 4)
        and all(isinstance(v, str) for v in donor[:3])
        and all(type(v) is int and v >= 0 for v in donor[3:])
    )


def find_problem(donor, game_res: Path | None = None) -> str | None:
    if not is_donor(donor):
        return f"donor {json.dumps(donor)} is not [archive, model, texture name] with an optional index of 0 or more"
    arc, member, tex_name, index = (*donor, None)[:4]
    arc_path = resolve_arc(arc, game_res)
    if not arc_path.is_file():
        return f"archive {arc} not found"
    if arc_path.read_bytes()[:4] != b"CRAR":
        return f"archive {arc} is not a plain CRAR archive, other kinds are not supported"
    files = [name for name, _ in iter_crar_files(arc_path) if name.lower() == member.lower()]
    if len(files) != 1:
        return f"{len(files)} files are named {member} in {arc}, the game needs exactly one"
    where = f"in {arc}/{member}"
    model = [t for t in iter_crar_textures(arc_path) if t[0] == files[0]]
    if not model:
        return f"no textures {where}"
    named = [t for t in model if t[1] == tex_name]
    if not named:
        return f"texture {tex_name} not found {where}"
    picked = [t for t in named if index in (None, t[8])]
    if not picked:
        return f"texture {tex_name} is not at index {index!r} {where}, use {' or '.join(str(t[8]) for t in named)}"
    if not picked[0][9]:
        return f"texture {tex_name} has missing or cut off pixels {where}"

    different = {}
    for _, _, fmt, w, h, data, pal_fmt, pal, k, has_pixels in picked:
        if has_pixels:
            different.setdefault((fmt, w, h, decode_gx_rgba(fmt, w, h, data, pal_fmt, pal).tobytes()), k)
    if len(different) > 1:
        return f"{len(different)} different textures are named {tex_name} {where}, add index {' or '.join(map(str, different.values()))}"
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("recipes", nargs="*", type=Path, help="default: every .tex.json in the library")
    p.add_argument("--game-res", type=Path, default=None)
    args = p.parse_args()

    recipes = args.recipes or sorted(ROOT.glob("*/*/*.tex.json"))
    donors = problems = 0
    for path in recipes:
        for t in json.loads(path.read_text(encoding="utf8"))["textures"]:
            if "donor" not in t:
                continue
            donors += 1
            problem = find_problem(t["donor"], args.game_res)
            if problem:
                problems += 1
                print(f"{path}: {t['name']}: {problem}")
    print(f"Checked {donors} donors in {len(recipes)} files, {problems} problems.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
