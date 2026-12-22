# /// script
# requires-python = ">=3.10"
# dependencies = ["imageio-ffmpeg", "numpy", "pillow", "yt-dlp"]
# ///
"""Turn reels and screenshots into things Claude can read: contact sheets, motion strips, transcript, caption.

Overview (many at once):  uv run watch.py URL_OR_FILE [URL_OR_FILE ...]
With what is said aloud:  uv run --with faster-whisper watch.py --speech URL_OR_FILE
Close look at one motion: uv run watch.py FILE --from 3.2 --to 4.4 --fps 20
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
CACHE = Path(os.environ.get("SATCHEL_HOME", Path.home() / ".satchel")) / "cache"
PHOTOS = {".jpg", ".jpeg", ".png", ".webp"}
PROBE_FPS = 10
PROBE_SIZE = 64


def run(cmd):
    return subprocess.run(cmd, capture_output=True, timeout=300)


def fetch(source):
    """Return (video path, metadata, output folder)."""
    local = Path(source)
    if local.is_file():
        key = hashlib.sha1(str(local.resolve()).encode()).hexdigest()[:6]
        out = CACHE / f"{re.sub(r'[^A-Za-z0-9_-]+', '-', local.stem)[:40]}-{key}"
        out.mkdir(parents=True, exist_ok=True)
        return local.resolve(), {"source": str(local.resolve())}, out

    if not re.match(r"https?://", source):
        raise RuntimeError("not a file or a link")
    out = CACHE / hashlib.sha1(source.split("?")[0].encode()).hexdigest()[:10]
    out.mkdir(parents=True, exist_ok=True)
    if not list(out.glob("video.*")):
        done = run([
            sys.executable, "-m", "yt_dlp", "--no-playlist", "--no-progress",
            "--ffmpeg-location", FFMPEG, "--write-info-json",
            "-f", "bv*[height<=1280]+ba/b[height<=1280]/b", "--merge-output-format", "mp4",
            "-o", str(out / "video.%(ext)s"), "--", source,
        ])
        if done.returncode:
            raise RuntimeError(done.stderr.decode(errors="replace").strip()[-600:])
    videos = [p for p in out.glob("video.*") if p.suffix in {".mp4", ".webm", ".mkv", ".mov"}]
    if not videos:
        raise RuntimeError("no video in this post (it may be a photo or carousel)")
    meta = {"source": source}
    info = out / "video.info.json"
    if info.exists():
        data = json.loads(info.read_text(encoding="utf-8"))
        meta.update(author=data.get("uploader") or data.get("channel"), caption=data.get("description"))
    return videos[0], meta, out


def duration_of(video):
    text = run([FFMPEG, "-hide_banner", "-i", str(video)]).stderr.decode(errors="replace")
    found = re.search(r"Duration: (\d+):(\d+):([\d.]+)", text)
    if not found:
        raise RuntimeError("could not read this video")
    h, m, s = found.groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def motion_profile(video):
    """Average pixel change between probe frames, as [(second, amount)]."""
    raw = run([FFMPEG, "-v", "error", "-i", str(video), "-vf",
               f"fps={PROBE_FPS},scale={PROBE_SIZE}:{PROBE_SIZE},format=gray",
               "-f", "rawvideo", "-"]).stdout
    count = len(raw) // PROBE_SIZE ** 2
    frames = np.frombuffer(raw[:count * PROBE_SIZE ** 2], np.uint8).reshape(count, -1).astype(np.int16)
    change = np.abs(np.diff(frames, axis=0)).mean(axis=1) if count > 1 else np.array([])
    return [((i + 1) / PROBE_FPS, float(v)) for i, v in enumerate(change)]


def motion_windows(profile, limit=4, gap=0.4):
    """Longest-changing stretches: where to take a closer look."""
    if not profile:
        return []
    values = [v for _, v in profile]
    threshold = max(1.0, float(np.percentile(values, 60)))
    windows = []
    for t, v in profile:
        if v < threshold:
            continue
        if windows and t - windows[-1][1] <= gap:
            windows[-1][1] = t
            windows[-1][2] += v
        else:
            windows.append([max(0, t - 1 / PROBE_FPS), t, v])
    top = sorted(windows, key=lambda w: -w[2])[:limit]
    return [(round(a, 1), round(b, 1)) for a, b, _ in sorted(top)]


def sheet(video, start, end, fps, path, columns, width):
    """Tile timestamped frames from start..end into one image."""
    tiles = path.parent / f"tiles-{path.stem}"
    tiles.mkdir(exist_ok=True)
    for old in tiles.glob("*.jpg"):
        old.unlink()
    run([FFMPEG, "-v", "error", "-y", "-ss", f"{start:.3f}", "-i", str(video),
         "-t", f"{max(end - start, 0.05):.3f}", "-vf", f"fps={fps:.4f},scale={width}:-2",
         "-q:v", "3", str(tiles / "%04d.jpg")])
    files = sorted(tiles.glob("*.jpg"))
    if not files:
        raise RuntimeError("no frames came out")
    images = [Image.open(f).convert("RGB") for f in files]
    w, h = images[0].size
    columns = min(columns, len(images))
    canvas = Image.new("RGB", (columns * w, math.ceil(len(images) / columns) * h))
    font = ImageFont.load_default(size=18)
    draw = ImageDraw.Draw(canvas)
    for i, image in enumerate(images):
        x, y = (i % columns) * w, (i // columns) * h
        canvas.paste(image, (x, y))
        draw.text((x + 6, y + 4), f"{start + i / fps:.2f}s", font=font, fill="white",
                  stroke_width=3, stroke_fill="black")
    canvas.save(path, quality=88)
    return path


def remember(meta, out):
    """Keep the details beside the frames, so bag.py can file them without retyping."""
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return meta


def look(source):
    try:
        video, meta, out = fetch(source)
        meta["folder"] = str(out)
        if video.suffix.lower() in PHOTOS:
            photo = Image.open(video).convert("RGB")
            photo.thumbnail((1600, 1600))
            photo.save(out / "overview.jpg", quality=88)
            meta["overview"] = str(out / "overview.jpg")
            return remember(meta, out), out
        length = duration_of(video)
        count = min(24, max(12, round(length / 1.5)))
        overview = sheet(video, 0, length, count / length, out / "overview.jpg", 6, 260)
        meta.update(video=str(video), seconds=round(length, 1), overview=str(overview),
                    motion=motion_windows(motion_profile(video)))
        return remember(meta, out), out
    except Exception as error:  # one bad link must not sink the batch
        return {"source": source, "error": str(error)}, None


def transcribe(results):
    from faster_whisper import WhisperModel
    model = WhisperModel("base", device="cpu", compute_type="int8")
    for meta, out in results:
        if "video" not in meta:
            continue
        saved = out / "transcript.txt"
        if not saved.exists():
            # Decode with ffmpeg: faster-whisper's own reader breaks on newer PyAV.
            raw = run([FFMPEG, "-v", "error", "-i", meta["video"], "-vn",
                       "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]).stdout
            text = ""
            if raw:
                audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
                try:
                    segments, _ = model.transcribe(audio, vad_filter=True)
                    text = "\n".join(f"[{s.start:.1f}] {s.text.strip()}" for s in segments)
                except Exception as error:  # keep the frames even if speech fails
                    meta["speech_error"] = str(error)
                    continue
            saved.write_text(text, encoding="utf-8")
        meta["speech"] = saved.read_text(encoding="utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("sources", nargs="+")
    parser.add_argument("--from", dest="start", type=float)
    parser.add_argument("--to", dest="end", type=float)
    parser.add_argument("--fps", type=float, default=15)
    parser.add_argument("--speech", action="store_true")
    args = parser.parse_args()
    if args.speech and not importlib.util.find_spec("faster_whisper"):
        parser.error("speech needs: uv run --with faster-whisper watch.py --speech ...")
    CACHE.mkdir(parents=True, exist_ok=True)

    if args.start is not None and args.end is not None:
        if args.end <= args.start or (args.end - args.start) * args.fps > 60:
            parser.error("pick a window that gives 1-60 frames")
        video, _, out = fetch(args.sources[0])
        name = f"motion-{args.start:g}-{args.end:g}.jpg"
        print(sheet(video, args.start, args.end, args.fps, out / name, 6, 300))
        return 0

    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(look, args.sources))
    if args.speech and any("video" in meta for meta, _ in results):
        transcribe(results)
    print(json.dumps([meta for meta, _ in results], indent=2, ensure_ascii=False))
    return 1 if all("error" in meta for meta, _ in results) else 0


if __name__ == "__main__":
    sys.exit(main())
