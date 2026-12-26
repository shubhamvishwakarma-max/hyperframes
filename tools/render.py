"""Render a film's frames. Skips finished frames and continues after a stop.

  python tools/render.py films/001-table-light --time       one frame at final quality, prints the hours
  python tools/render.py films/001-table-light              all missing frames
  python tools/render.py films/001-table-light --restart    throw old frames away and start again
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import film as F


def fingerprint(film):
    """Changes when the scene, its assets or film.json change, so old and new frames never mix."""
    h = hashlib.sha256()
    files = [film / "film.json"]
    for sub in ("scene", "assets"):
        files += sorted(p for p in (film / sub).rglob("*")
                        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".md")
    for p in files:
        h.update(p.relative_to(film).as_posix().encode() + b"\0")
        with p.open("rb") as f:
            h.update(hashlib.file_digest(f, "sha256").digest())
    return h.hexdigest()


def run(film, cfg, numbers, out, quality):
    words = {"film": film, "frames": ",".join(map(str, numbers)), "out": out, "quality": quality,
             "width": cfg["width"], "height": cfg["height"], "fps": cfg["fps"]}
    cmd = [str(part).format(**words) for part in cfg["renderer"]]
    if cmd[0] == "python":
        cmd[0] = sys.executable
    if subprocess.run(cmd, cwd=film).returncode:
        raise SystemExit("The renderer failed. Finished frames are kept; run again to continue.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film")
    ap.add_argument("--time", action="store_true")
    ap.add_argument("--restart", action="store_true")
    ap.add_argument("--chunk", type=int, default=10, help="frames per renderer start")
    a = ap.parse_args()
    if a.chunk < 1:
        ap.error("--chunk must be at least 1")
    film, cfg = F.load(a.film)
    if not cfg.get("renderer"):
        raise SystemExit("film.json has no renderer yet")

    if a.time:
        with tempfile.TemporaryDirectory() as tmp:
            middle, start = cfg["count"] // 2, time.time()
            run(film, cfg, [middle], tmp, "final")
            sec = time.time() - start
            if not F.is_finished(Path(tmp) / f"{middle:05d}.png", cfg):
                raise SystemExit("The renderer did not write a correct frame")
        print(f"One final frame: {sec:.1f} s. {cfg['count']} frames: about {sec * cfg['count'] / 3600:.2f} hours")
        return

    frames, work, mark = film / "frames", film / "frames" / ".part", film / "frames" / ".fingerprint"
    if a.restart and frames.exists():
        shutil.rmtree(frames)
    frames.mkdir(exist_ok=True)
    now = fingerprint(film)
    existing = any(F.NAME.match(p.name) for p in frames.iterdir())
    if existing and (not mark.exists() or mark.read_text() != now):
        raise SystemExit("The scene changed since these frames were rendered. Use --restart to render them all again.")
    mark.write_text(now)

    todo = [i for i in range(cfg["count"]) if not F.is_finished(frames / f"{i:05d}.png", cfg)]
    print(f"{cfg['count'] - len(todo)} finished, {len(todo)} to do", flush=True)
    start, done = time.time(), 0
    for k in range(0, len(todo), a.chunk):
        shutil.rmtree(work, ignore_errors=True)
        work.mkdir()
        chunk = todo[k:k + a.chunk]
        try:
            run(film, cfg, chunk, work, "final")
        finally:  # also after a stop: keep what is complete
            for i in chunk:
                p = work / f"{i:05d}.png"
                if F.is_finished(p, cfg):
                    p.replace(frames / p.name)
                    done += 1
        missing = [i for i in chunk if not (frames / f"{i:05d}.png").exists()]
        if missing:
            raise SystemExit(f"The renderer did not write frames {missing}")
        left = (time.time() - start) / done * (len(todo) - done) / 60
        print(f"{done}/{len(todo)}  about {left:.1f} min left", flush=True)
    shutil.rmtree(work, ignore_errors=True)
    print("All frames finished")


if __name__ == "__main__":
    main()
