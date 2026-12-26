"""Compare neighboring frames and print every jump: python tools/jumps.py films/001-table-light

The picture is split into 16 x 9 blocks. A block jumps when it changes much more between two frames
than it and the blocks around it do in the frames before and after. So a small object that pops is
found too, and steady fast motion is not reported. Planned cuts are reported as jumps.
Also prints frozen frames (exact copies of the frame before).
"""
import argparse

import numpy as np
from PIL import Image

import film as F

BX, BY, CELL, WINDOW = 16, 9, 30, 4


def dilate(b):
    p = np.pad(b, 1, mode="edge")
    return np.max([p[y:y + b.shape[0], x:x + b.shape[1]] for y in range(3) for x in range(3)], axis=0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film")
    ap.add_argument("--factor", type=float, default=4, help="how many times stronger than its surroundings")
    ap.add_argument("--floor", type=float, default=0.6, help="smallest block change that counts, in %% of white")
    a = ap.parse_args()
    film, cfg = F.load(a.film)
    diffs, frozen, before, small_before = [], [], None, None
    for i, path in enumerate(F.all_frames(film, cfg)):
        with Image.open(path) as im:
            im = im.convert("RGB")
            raw = im.tobytes()
            small = np.asarray(im.resize((BX * CELL, BY * CELL), Image.Resampling.BOX), np.float32) / 2.55
        if before is not None:
            d = np.abs(small - small_before).reshape(BY, CELL, BX, CELL, 3).mean(axis=(1, 3, 4))
            diffs.append(d)
            if raw == before:
                frozen.append(i)
        before, small_before = raw, small
    jumps = 0
    for k, d in enumerate(diffs):
        near = [diffs[j] for j in range(max(0, k - WINDOW), min(len(diffs), k + WINDOW + 1)) if j != k]
        usual = dilate(np.median(near, axis=0)) if near else np.zeros_like(d)
        bad = (d > a.floor) & (d > a.factor * usual)
        if bad.any():
            jumps += 1
            y, x = np.unravel_index(np.argmax(np.where(bad, d, 0)), d.shape)
            print(f"JUMP    frame {k} -> {k + 1}  at {(k + 1) / cfg['fps']:.3f} s  change {d[y, x]:.1f}% "
                  f"(usual {usual[y, x]:.1f}%)  {bad.sum()} of {BX * BY} blocks, strongest at column {x + 1} row {y + 1}")
    for i in frozen:
        print(f"FROZEN  frame {i} is an exact copy of frame {i - 1}")
    print(f"{jumps} jumps, {len(frozen)} frozen frames in {cfg['count']} frames")


if __name__ == "__main__":
    main()
