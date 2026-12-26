"""Trace the logo file into outlines, in logo pixels: python scene/trace_logo.py"""
import json
from pathlib import Path

import cv2
import numpy as np

LOGO = Path(__file__).resolve().parents[1] / "assets" / "logo"
UP = 4  # trace on an enlarged picture for outlines finer than one pixel

img = cv2.imread(str(LOGO / "logo.jpg")).astype(np.float32)
h, w = img.shape[:2]
flat = img.reshape(-1, 3)
gold = np.median(flat[np.abs(flat - (61, 121, 165)).max(1) < 25], axis=0)
dark = np.median(flat[np.abs(flat - (61, 59, 58)).max(1) < 25], axis=0)
white = np.array([255, 255, 255], np.float32)


def outlines(color, y0, y1):
    """How much of `color` against white, traced at one half."""
    axis = color - white
    amount = np.clip(((img - white) @ axis) / (axis @ axis), 0, 1).astype(np.float32)
    amount[: max(y0, 0)] = 0
    amount[y1:] = 0
    amount = cv2.copyMakeBorder(amount, 2, 2, 2, 2, cv2.BORDER_CONSTANT)
    big = cv2.GaussianBlur(cv2.resize(amount, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC), (0, 0), 1.5)
    found, _ = cv2.findContours((big > 0.5).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for c in found:
        if cv2.contourArea(c) > 60 * UP * UP:
            p = cv2.approxPolyDP(c, 1.1, True)[:, 0] / UP - 2 + 0.5 / UP
            out.append([[round(float(x), 2), round(float(y), 2)] for x, y in p])
    return out


split = 594  # empty row between the half sun and VACATIONS, in a 1123 pixel wide logo
split = round(split * w / 1123)
shapes = {"width": w, "height": h, "sun": outlines(gold, 0, split), "word": outlines(dark, split, h),
          "gold": [int(v) for v in gold[::-1]], "dark": [int(v) for v in dark[::-1]]}
(LOGO / "shapes.json").write_text(json.dumps(shapes))
print(w, h, "gold", shapes["gold"], "dark", shapes["dark"], [len(s) for s in shapes["sun"]], [len(s) for s in shapes["word"]])

# check: fill the outlines and compare with the file
redraw = np.full((h * 4, w * 4, 3), 255, np.uint8)
for key, color in (("sun", gold), ("word", dark)):
    cv2.fillPoly(redraw, [np.round(np.array(s) * 4).astype(np.int32) for s in shapes[key]], color.tolist())
redraw = cv2.resize(redraw, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
print(f"pixels that differ clearly from the file: {(np.abs(redraw - img).max(2) > 90).mean() * 100:.3f}%")
