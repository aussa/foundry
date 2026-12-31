from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    scripts = sorted(
        p for p in ROOT.glob("*/*/build.py")
        if p.parts[-3] != "tools" and not p.parts[-3].startswith(".")
    )
    for s in scripts:
        print(f"Building {s.relative_to(ROOT)}...")
        subprocess.run([sys.executable, str(s)], check=True)
    print(f"Built {len(scripts)} assets.")


if __name__ == "__main__":
    main()
