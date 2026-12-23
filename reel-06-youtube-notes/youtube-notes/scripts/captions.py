"""Save a YouTube video's captions as timestamped text.

Usage: python captions.py <youtube-url> <out-folder>
Needs: pip install yt-dlp
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def stamp(seconds):
    return f"{int(seconds) // 60:02d}:{int(seconds) % 60:02d}"


def main(url, out):
    if not re.match(r"https://(www\.)?(youtube\.com/watch\?|youtu\.be/)", url):
        sys.exit("Give a full YouTube video link.")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    cmd = [sys.executable, "-m", "yt_dlp", "--skip-download", "--no-playlist",
           "--write-subs", "--write-auto-subs", "--sub-langs", "en-orig,en,hi-orig", "--ignore-errors",
           "--sub-format", "json3", "--write-info-json",
           "-o", str(out / "video")]
    if shutil.which("node"):
        cmd += ["--js-runtimes", "node"]
    subprocess.run(cmd + ["--", url], check=False)

    files = sorted(out.glob("video*.json3"), key=lambda p: "en" not in p.name)
    if not files:
        sys.exit("This video has no captions, so notes cannot be made.")

    lines, block, start = [], [], None
    for event in json.loads(files[0].read_text(encoding="utf-8")).get("events", []):
        text = "".join(s.get("utf8", "") for s in event.get("segs", []))
        text = " ".join(text.split())
        if not text:
            continue
        time = event["tStartMs"] / 1000
        start = time if start is None else start
        block.append(text)
        if time - start >= 15:
            lines.append(f"[{stamp(start)}] {' '.join(block)}")
            block, start = [], None
    if block:
        lines.append(f"[{stamp(start)}] {' '.join(block)}")

    info = json.loads((out / "video.info.json").read_text(encoding="utf-8"))
    meta = {key: info.get(key) for key in ("id", "title", "channel", "duration")}
    (out / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    (out / "transcript.txt").write_text("\n".join(lines), encoding="utf-8")
    print(f"{meta['title']} ({stamp(meta['duration'])}): {len(lines)} caption blocks")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
