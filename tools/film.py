"""Shared helpers: read a film's settings and check its frames.

film.json holds {"width","height","fps","seconds","renderer"}. "renderer" is a command as a list.
These words are filled in: {film} {frames} {out} {width} {height} {fps} {quality}
  {frames}  comma separated frame numbers, starting at 0
  {out}     folder where the renderer writes 00000.png, 00001.png, ...
The time of frame n is n / fps.
"""
import json
import re
from pathlib import Path

from PIL import Image

NAME = re.compile(r"^\d{5}\.png$")


def load(folder):
    film = Path(folder).resolve()
    path = film / "film.json"
    if not path.is_file():
        raise SystemExit(f"No film.json in {film}")
    cfg = json.loads(path.read_text("utf-8"))
    count = cfg["seconds"] * cfg["fps"]
    if abs(count - round(count)) > 1e-6 or count < 1:
        raise SystemExit("seconds x fps must be a whole number of frames")
    cfg["count"] = round(count)
    return film, cfg


def is_finished(path, cfg):
    """True only for a complete PNG of the right size. A half-written file is not finished."""
    try:
        with Image.open(path) as im:
            if im.size != (cfg["width"], cfg["height"]):
                return False
            im.load()
        return True
    except (OSError, SyntaxError, ValueError):
        return False


def all_frames(film, cfg):
    """Every frame path in order. Stops if one is missing or damaged."""
    paths = [film / "frames" / f"{i:05d}.png" for i in range(cfg["count"])]
    bad = [p.name for p in paths if not is_finished(p, cfg)]
    if bad:
        more = " ..." if len(bad) > 8 else ""
        raise SystemExit(f"{len(bad)} of {cfg['count']} frames missing or damaged: {', '.join(bad[:8])}{more}")
    return paths
