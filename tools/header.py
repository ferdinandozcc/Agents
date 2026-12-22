"""Rebuilds docs/header.gif, the terminal-style summary at the top of the README.

  python tools/header.py
The figures come from this README (runs of 12 December 2026). Needs Pillow.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BG, INK, CMD, OUT, DIM = (24, 37, 67), (19, 35, 58), (152, 214, 170), (236, 241, 248), (150, 165, 190)
STEPS = [
    ("python -m pytest", "950 tests pass, no API key needed"),
    ("python -m evals.baseline", "a copy of the input passes 43% of checks"),
    ("python -m evals.run --live", "the real agents pass 143 of 144 checks (99%)"),
    ("python -m evals.run --live --repeat 3", "19 of 22 cases pass all three runs (86%)"),
]
W, H = 960, 520


def frame(shown: int) -> Image.Image:
    img = Image.new("RGB", (W, H + 46), INK)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, H), fill=BG)
    mono, title, cap = ImageFont.truetype(MONO, 22), ImageFont.truetype(BOLD, 26), ImageFont.truetype(BOLD, 18)
    d.text((40, 34), "111 AI agents on one tested loop", font=title, fill=OUT)
    d.text((40, 72), "github.com/ferdinandozcc/Agents", font=mono, fill=DIM)
    y = 130
    for cmd, out in STEPS[:shown]:
        d.text((40, y), "$ " + cmd, font=mono, fill=CMD)
        d.text((64, y + 32), out, font=mono, fill=OUT)
        y += 90
    d.text((21, H + 12), "Summary of the repo's test and eval runs of 12 December 2026", font=cap, fill=(255, 255, 255))
    return img.convert("P", palette=Image.ADAPTIVE, colors=64)


def main() -> None:
    frames = [frame(n) for n in range(1, len(STEPS) + 1)]
    frames[0].save(ROOT / "docs" / "header.gif", save_all=True, append_images=frames[1:],
                   duration=[2000] * (len(frames) - 1) + [4500], loop=0, optimize=True)


if __name__ == "__main__":
    main()
