"""Frames and sound into out/<film>.mp4 (H.264, yuv420p, AAC):

  python tools/encode.py films/001-table-light            uses sound/mix.wav
  python tools/encode.py films/001-table-light --silent   without sound, for drafts
"""
import argparse
import json
import subprocess

import film as F


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json",
                          str(path)], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film")
    ap.add_argument("--silent", action="store_true")
    ap.add_argument("--crf", type=int, default=15, help="lower is better and bigger")
    a = ap.parse_args()
    film, cfg = F.load(a.film)
    F.all_frames(film, cfg)
    if cfg["width"] % 2 or cfg["height"] % 2:
        raise SystemExit("yuv420p needs an even width and height")
    sound, seconds = film / "sound" / "mix.wav", cfg["count"] / cfg["fps"]
    if not a.silent:
        if not sound.is_file():
            raise SystemExit(f"No {sound}. Make the sound first or use --silent.")
        length = float(probe(sound)["format"]["duration"])
        if abs(length - seconds) > 0.05:
            raise SystemExit(f"The sound is {length:.2f} s but the film is {seconds:.2f} s")
    out = film / "out" / f"{film.name}.mp4"
    out.parent.mkdir(exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(cfg["fps"]), "-i", str(film / "frames" / "%05d.png")]
    if not a.silent:
        cmd += ["-i", str(sound), "-c:a", "aac", "-b:a", "320k", "-ar", "48000"]
    cmd += ["-frames:v", str(cfg["count"]), "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf), "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    streams = {s["codec_type"]: s for s in probe(out)["streams"]}
    v = streams["video"]
    if (v["codec_name"], v["pix_fmt"], int(v["nb_read_frames"])) != ("h264", "yuv420p", cfg["count"]):
        raise SystemExit(f"Check failed: {v['codec_name']} {v['pix_fmt']} {v['nb_read_frames']} frames")
    if not a.silent and "audio" not in streams:
        raise SystemExit("Check failed: no sound in the file")
    print(f"{out}  {v['width']}x{v['height']}  {cfg['fps']} fps  {seconds:g} s  {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
