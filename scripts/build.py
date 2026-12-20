#!/usr/bin/env python3
"""Build the 1-bit SugarCube theme.

    python3 scripts/build.py                 # dist/ only
    python3 scripts/build.py --demo FORMAT   # dist/ + docs/ demo

dist/   paste-ready files: 1bit.css (font inlined), 1bit.js, glyphs.css
docs/   the demo story, compiled with the theme baked in
        docs/index.html          built-in icons
        docs/glyphs/index.html   with glyphs.css

FORMAT is SugarCube's format.js (from a SugarCube release zip, or the
story-formats folder inside Twine). Standard library only, no Tweego.
"""
import argparse
import base64
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, DIST, DOCS, DEMO = ROOT / "src", ROOT / "dist", ROOT / "docs", ROOT / "demo"
FONT = "fonts/monogram-extended.woff2"


def build_dist():
    DIST.mkdir(exist_ok=True)
    font = base64.b64encode((SRC / FONT).read_bytes()).decode()
    css = (SRC / "1bit.css").read_text()
    ref = f'url("{FONT}")'
    if ref not in css:
        sys.exit(f"build: {ref} not found in src/1bit.css")
    css = css.replace(ref, f'url("data:font/woff2;base64,{font}")')
    (DIST / "1bit.css").write_text(css)
    for name in ("1bit.js", "glyphs.css"):
        (DIST / name).write_text((SRC / name).read_text())
    print(f"dist/1bit.css  {len(css) // 1024} KB")


HEADER = re.compile(r"^::\s*(.*?)\s*(?:\[(.*?)\])?\s*(\{.*\})?\s*$")


def parse_twee(text):
    passages, cur = [], None
    for line in text.splitlines():
        if line.startswith("::"):
            m = HEADER.match(line)
            cur = {"name": m.group(1), "tags": (m.group(2) or "").split(), "body": []}
            passages.append(cur)
        elif cur is not None:
            cur["body"].append(line[1:] if line.startswith("\\::") else line)
    for p in passages:
        p["text"] = "\n".join(p["body"]).strip("\n")
    return passages


def compile_story(template, passages, css, js):
    special = {p["name"]: p["text"] for p in passages}
    data = json.loads(special["StoryData"])
    title = special["StoryTitle"].strip()
    story = [p for p in passages if p["name"] not in ("StoryTitle", "StoryData")]
    scripts = [p["text"] for p in story if "script" in p["tags"]]
    styles = [p["text"] for p in story if "stylesheet" in p["tags"]]
    story = [p for p in story if not {"script", "stylesheet"} & set(p["tags"])]

    esc = lambda s: html.escape(s, quote=True)
    pid = {p["name"]: i for i, p in enumerate(story, 1)}
    out = [
        f'<tw-storydata name="{esc(title)}" startnode="{pid[data["start"]]}" '
        f'creator="sugarcube-theme-1bit" creator-version="1.0.0" '
        f'ifid="{data["ifid"]}" zoom="1" format="{data["format"]}" '
        f'format-version="{data["format-version"]}" options="" hidden>',
        '<style role="stylesheet" id="twine-user-stylesheet" type="text/twine-css">'
        + "\n".join([css, *styles]) + "</style>",
        '<script role="script" id="twine-user-script" type="text/twine-javascript">'
        + "\n".join([js, *scripts]) + "</script>",
    ]
    for i, p in enumerate(story, 1):
        out.append(
            f'<tw-passagedata pid="{i}" name="{esc(p["name"])}" tags="{esc(" ".join(p["tags"]))}" '
            f'position="{100 * i},100" size="100,100">{esc(p["text"])}</tw-passagedata>'
        )
    out.append("</tw-storydata>")
    return template.replace("{{STORY_NAME}}", esc(title)).replace("{{STORY_DATA}}", "".join(out))


def load_format(path):
    raw = Path(path).read_text()
    fmt = json.loads(raw[raw.index("(") + 1 : raw.rindex(")")])
    print(f"format: {fmt['name']} {fmt['version']}")
    return fmt["source"]


def build_demo(format_path):
    template = load_format(format_path)
    passages = parse_twee((DEMO / "demo.twee").read_text())
    css = (DIST / "1bit.css").read_text()
    js = (DIST / "1bit.js").read_text()
    glyphs = (DIST / "glyphs.css").read_text()
    for target, sheet in ((DOCS, css), (DOCS / "glyphs", css + "\n" + glyphs)):
        target.mkdir(parents=True, exist_ok=True)
        (target / "index.html").write_text(compile_story(template, passages, sheet, js))
        print(f"{(target / 'index.html').relative_to(ROOT)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", metavar="FORMAT", help="path to SugarCube's format.js")
    args = ap.parse_args()
    build_dist()
    if args.demo:
        build_demo(args.demo)
