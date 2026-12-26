"""One picture with 15 frames of the film: python tools/sheet.py films/001-table-light"""
import sys

from PIL import Image, ImageDraw, ImageFont

import film as F

COLS, ROWS, W, GAP, BAR = 5, 3, 640, 8, 30


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    film, cfg = F.load(sys.argv[1])
    paths = F.all_frames(film, cfg)
    h, n = round(W * cfg["height"] / cfg["width"]), COLS * ROWS
    sheet = Image.new("RGB", (COLS * (W + GAP) + GAP, ROWS * (h + BAR + GAP) + GAP), (24, 24, 24))
    draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(18)
    for k in range(n):
        i = round(k * (len(paths) - 1) / (n - 1))
        x, y = GAP + (k % COLS) * (W + GAP), GAP + (k // COLS) * (h + BAR + GAP)
        with Image.open(paths[i]) as im:
            sheet.paste(im.convert("RGB").resize((W, h), Image.Resampling.LANCZOS), (x, y))
        draw.text((x + 4, y + h + 4), f"{i / cfg['fps']:.2f} s   frame {i}", fill=(220, 220, 220), font=font)
    out = film / "out" / "sheet.png"
    out.parent.mkdir(exist_ok=True)
    sheet.save(out)
    print(out)


if __name__ == "__main__":
    main()
