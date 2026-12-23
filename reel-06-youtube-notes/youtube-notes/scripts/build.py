"""Check timestamps, then turn notes.json into a handwritten-style HTML and PDF.

Usage: python build.py <run-folder>
The folder needs notes.json, transcript.txt and meta.json.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from html import escape
from pathlib import Path

COLORS = ["#c2410c", "#1d4ed8", "#15803d", "#7e22ce", "#be123c", "#0f766e"]


def seconds(stamp):
    total = 0
    for part in stamp.split(":"):
        total = total * 60 + int(part)
    return total


def check_timestamps(items, blocks, duration):
    """Every item needs a keyword spoken between 20 s before and 75 s after its time."""
    problems = []
    for item in items:
        at = seconds(item["at"])
        spoken = " ".join(text for t, text in blocks if at - 20 <= t <= at + 75).lower()
        if at > duration or not any(k.lower() in spoken for k in item["keys"]):
            problems.append(f"{item['at']} {item.get('title') or item.get('q')}")
    return problems


def box(x, y, w, text, color):
    lines = text.split("|")
    h = 26 + 22 * len(lines)
    out = (f'<rect x="{x}" y="{y - h / 2}" width="{w}" height="{h}" rx="12" fill="#fff" '
           f'stroke="{color}" stroke-width="2.5"/>')
    for i, line in enumerate(lines):
        ty = y - (len(lines) - 1) * 11 + i * 22 + 6
        out += f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle">{escape(line)}</text>'
    return out


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#333" stroke-width="2" marker-end="url(#a)"/>'


def diagram(spec, color):
    nodes = spec["nodes"]
    if spec["type"] == "flow":
        gap, width = 46, (760 - 46 * (len(nodes) - 1)) / len(nodes)
        height = 130
        body = "".join(box(i * (width + gap), 65, width, n, color) for i, n in enumerate(nodes))
        body += "".join(arrow(i * (width + gap) + width + 4, 65, (i + 1) * (width + gap) - 6, 65)
                        for i in range(len(nodes) - 1))
    elif spec["type"] == "fork":
        height = 76 * (len(nodes) - 1)
        body = box(0, height / 2, 260, nodes[0], color)
        for i, n in enumerate(nodes[1:]):
            y = 38 + i * 76
            body += arrow(266, height / 2, 434, y) + box(440, y, 320, n, color)
    else:  # ring
        height = 340
        body = f'<ellipse cx="380" cy="170" rx="190" ry="120" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="9 7"/>'
        spots = [(380, 50), (570, 170), (380, 290), (190, 170)]
        for (x, y), n in zip(spots, nodes):
            body += box(x - 75, y, 150, n, color)
        body += '<text x="380" y="176" text-anchor="middle">walk clockwise &#8635;</text>'
    return (f'<svg viewBox="-4 -4 768 {height + 8}"><defs><marker id="a" viewBox="0 0 10 10" refX="8" '
            f'refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" '
            f'fill="#333"/></marker></defs>{body}</svg>')


def render(notes, meta):
    link = lambda at: (f'<a href="https://youtu.be/{escape(meta["id"])}?t={seconds(at)}">'
                       f'&#9654; {escape(at)}</a>')
    html = [f'''<!doctype html><meta charset="utf-8"><title>{escape(meta["title"])}</title><style>
@page{{size:A4;margin:9mm 0}}
body{{margin:0;font:15px/1.75 "Segoe Print","Comic Sans MS",cursive;color:#1f2a44;background:#fffdf6;
-webkit-print-color-adjust:exact;print-color-adjust:exact}}
main{{padding:30px 44px}} h1{{font-size:27px;line-height:1.4;margin:0}}
h2{{font-size:20px;margin:0 0 4px}} section{{break-inside:avoid;margin:22px 0;border-left:4px solid;padding-left:16px}}
a{{color:#be123c;border:1.5px solid;border-radius:20px;padding:0 9px;text-decoration:none;font-size:12px;white-space:nowrap}}
mark{{background:#fde68a}} svg{{width:100%;margin-top:8px;font:15px "Segoe Print",cursive}}
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.card{{break-inside:avoid;border:2px solid #1f2a44;border-radius:12px;padding:10px 14px;background:#fff}}
ol.c{{columns:2;padding-left:20px}}
</style><main><h1>{escape(meta["title"])}</h1>
<p>Video by {escape(meta["channel"])}. Notes in my own words. Tap a time to open that moment.</p>
<h2>Contents</h2><ol class="c">''']
    html += [f"<li>{escape(t['title'])}</li>" for t in notes["topics"]]
    html.append("</ol>")
    for i, topic in enumerate(notes["topics"]):
        color = COLORS[i % len(COLORS)]
        points = "".join("<li>" + re.sub(r"\*(.+?)\*", r"<mark>\1</mark>", escape(p)) + "</li>"
                         for p in topic["points"])
        figure = diagram(topic["diagram"], color) if "diagram" in topic else ""
        html.append(f'<section style="border-color:{color}"><h2 style="color:{color}">{i + 1}. '
                    f'{escape(topic["title"])} {link(topic["at"])}</h2><ul>{points}</ul>{figure}</section>')
    html.append("<section><h2>Key terms</h2><ul>")
    html += [f"<li><mark>{escape(k)}</mark>: {escape(v)}</li>" for k, v in notes["terms"]]
    html.append('</ul></section><section><h2>Quick revision</h2><ul style="list-style:none">')
    html += [f"<li>&#9744; {escape(r)}</li>" for r in notes["revision"]]
    html.append('</ul></section><h2>Flashcards</h2><div class="cards">')
    html += [f'<div class="card"><b>Q. {escape(c["q"])}</b><br>{escape(c["a"])} {link(c["at"])}</div>'
             for c in notes["cards"]]
    return "".join(html) + "</div></main>"


def find_browser():
    found = shutil.which("chrome") or shutil.which("google-chrome") or shutil.which("chromium")
    if found:
        return found
    for base in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)")):
        for tail in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
            if base and (Path(base) / tail).exists():
                return str(Path(base) / tail)
    mac = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    return str(mac) if mac.exists() else None


def main(folder):
    folder = Path(folder).resolve()
    notes = json.loads((folder / "notes.json").read_text(encoding="utf-8"))
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    blocks = [(seconds(m[1]), m[2]) for m in
              re.finditer(r"^\[(\d+:\d\d)\] (.*)$", (folder / "transcript.txt").read_text(encoding="utf-8"), re.M)]

    timed = notes["topics"] + notes["cards"]
    problems = check_timestamps(timed, blocks, meta["duration"])
    if problems:
        sys.exit("Fix these timestamps:\n" + "\n".join(problems))

    page = folder / "notes.html"
    page.write_text(render(notes, meta), encoding="utf-8")
    print(f"{len(notes['topics'])} topics, {sum('diagram' in t for t in notes['topics'])} diagrams, "
          f"{len(notes['cards'])} flashcards, {len(timed)} timestamps checked")
    browser = find_browser()
    if not browser:
        print(f"No Chrome or Edge found. Open {page} and print it to PDF.")
        return
    subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={folder / 'notes.pdf'}", page.as_uri()],
                   check=True, capture_output=True)
    print(folder / "notes.pdf")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
