"""Rebuilds docs/tour.gif, the short tour of the live demo at the top of the README. Needs playwright and Pillow.

  python tools/tour.py

It films docs/index.html as built, one frame per step, so the tour always shows the page as it is.
"""
from io import BytesIO
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
STEPS = [("header", 2600), ("#case", 2800), ("#caseChecks", 3200), ("#floor", 2800), ("#runs", 3200), ("#library", 2400)]
SIZE = (1100, 620)


def main() -> None:
    frames = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": SIZE[0], "height": SIZE[1]})
        page.goto((ROOT / "docs" / "index.html").as_uri())
        for selector, _ in STEPS:
            page.evaluate("(s) => { const e = document.querySelector(s); window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - (s === 'header' ? 0 : 56)); }", selector)
            page.wait_for_timeout(350)
            frames.append(Image.open(BytesIO(page.screenshot())).convert("RGB").resize((880, 496), Image.LANCZOS))
        browser.close()
    palette = [f.quantize(colors=96, method=Image.MEDIANCUT, dither=Image.NONE) for f in frames]
    palette[0].save(ROOT / "docs" / "tour.gif", save_all=True, append_images=palette[1:],
                    duration=[ms for _, ms in STEPS], loop=0, optimize=False)
    print("wrote docs/tour.gif")


if __name__ == "__main__":
    main()
