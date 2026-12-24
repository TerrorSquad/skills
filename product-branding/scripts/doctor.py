#!/usr/bin/env python3
"""Branding doctor: the deployed site, the repository, and what is left open in docs/brand.md. Stdlib only.

    python3 doctor.py https://example.com/ [more pages...]
    python3 doctor.py --repo path/to/app [https://example.com/]

The HTML is read as served: tags a single-page app adds in the browser are not seen, by crawlers of social previews
either. FAIL counts towards the exit code, warn does not.
"""

import json
import re
import struct
import subprocess
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "brand-check/1"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read(), r.headers.get_content_type()


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.links, self.title, self.lang, self.in_title, self.h1 = {}, [], "", "", False, 0

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "meta":
            self.meta[a.get("property") or a.get("name", "")] = a.get("content", "")
        elif tag == "link":
            self.links.append(a)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def png_size(body):
    return struct.unpack(">II", body[16:24]) if body[:8] == b"\x89PNG\r\n\x1a\n" else None


DEFAULTS = ("vite app", "create next app", "nuxt app", "welcome to", "react app")


def check(url, say):
    head = Head()
    head.feed(get(url)[0].decode("utf-8", "replace"))
    title = head.title.strip()
    say(bool(title) and not any(d in title.lower() for d in DEFAULTS), f"title: {title!r}")
    say(bool(head.lang), f"html lang: {head.lang!r}")
    description = head.meta.get("description", "")
    say(50 <= len(description) <= 200, f"description: {len(description)} characters (50 to 200)")
    for name in ("og:title", "og:description", "og:image", "og:url", "twitter:card"):
        say(bool(head.meta.get(name)), name)
    image = head.meta.get("og:image", "")
    if image:
        say(image.startswith("https://"), "og:image is an absolute https address")
        try:
            body, kind = get(urllib.parse.urljoin(url, image))
            size = png_size(body)
            say(kind.startswith("image/"), f"og:image is served as {kind}")
            say(len(body) < 1_000_000, f"og:image weighs {len(body) // 1024} KB (under 1 MB)")
            if size:
                say(size[0] >= 1200 and size[1] >= 600, f"og:image is {size[0]}x{size[1]} (at least 1200x600)")
        except OSError as e:
            say(False, f"og:image does not load: {e}")
    rels = {rel: link.get("href", "") for link in head.links for rel in link.get("rel", "").split()}
    for rel in ("icon", "apple-touch-icon"):
        say(rel in rels, f"<link rel={rel}>")
        if rel in rels:
            try:
                get(urllib.parse.urljoin(url, rels[rel]))
            except OSError as e:
                say(False, f"{rel} does not load: {e}")
    say("theme-color" in head.meta, "theme-color")
    if "manifest" in rels:
        try:
            icons = json.loads(get(urllib.parse.urljoin(url, rels["manifest"]))[0]).get("icons", [])
            sizes = " ".join(i.get("sizes", "") for i in icons)
            say("192x192" in sizes and "512x512" in sizes, "manifest has 192 and 512 icons")
            say(any("maskable" in i.get("purpose", "") for i in icons), "manifest has a maskable icon")
        except (OSError, ValueError) as e:
            say(False, f"manifest does not load: {e}")
    else:
        say(False, "no web manifest (fine if the site is not installable)")


PLACEHOLDERS = re.compile(r"lorem ipsum|vite app|create next app|welcome to nuxt|acme (inc|corp)", re.I)
TEXT = {".vue", ".tsx", ".jsx", ".ts", ".js", ".html", ".svelte", ".astro", ".json", ".webmanifest"}


def files(root):
    """What git tracks, so that dependencies and builds are never read; every file where there is no git."""
    r = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True)
    if r.returncode == 0:
        return [root / line for line in r.stdout.splitlines()]
    skip = {"node_modules", ".git", "dist", "build", ".output", ".nuxt", ".next"}
    return [p for p in root.rglob("*") if p.is_file() and not skip & set(p.relative_to(root).parts)]


def check_repo(root, say, warn):
    all_files = files(root)
    paths = [p.relative_to(root).as_posix() for p in all_files]

    def has(pattern):
        return any(re.search(pattern, p, re.I) for p in paths)

    brand = root / "docs" / "brand.md"
    say(brand.is_file(), "docs/brand.md, the file of record")
    if brand.is_file():
        boxes = re.findall(r"^\s*- \[( |x|X|~)\] (.+)$", brand.read_text(encoding="utf-8"), re.M)
        say(bool(boxes), "docs/brand.md has the checklist")
        open_items = [text for mark, text in boxes if mark == " "]
        say(not open_items, f"checklist: {len(boxes) - len(open_items)} of {len(boxes)} closed")
        for text in open_items:
            print(f"         open: {text}")
    for pattern, what in (
        (r"(^|/)(icon|favicon)\.svg$", "an SVG icon"),
        (r"apple-touch-icon", "apple-touch-icon"),
        (r"(^|/)icon-192\.png$", "icon-192.png"),
        (r"(^|/)icon-512\.png$", "icon-512.png"),
        (r"(^|/)og[\w-]*\.(png|jpg)$|opengraph-image|OgImage", "a social image"),
    ):
        say(has(pattern), what)
    for pattern, what in (
        (r"(^|/)og[\w-]*\.html$|OgImage|opengraph-image\.(t|j)sx", "the social image has a source"),
        (r"(^|/)press-kit/", "press-kit/"),
        (r"robots\.txt|nuxt-?seo|robots\.(t|j)s$", "robots.txt"),
        (r"sitemap", "a sitemap"),
    ):
        warn(has(pattern), what)
    found = [
        p.relative_to(root).as_posix()
        for p in all_files
        if p.suffix in TEXT
        and not re.search(r"test|spec|lock|node_modules", p.as_posix())
        and p.is_file()
        and PLACEHOLDERS.search(p.read_text(encoding="utf-8", errors="ignore"))
    ]
    say(not found, "no placeholder or framework default text" + "".join(f"\n         {p}" for p in found[:10]))


def main(args):
    root = None
    if args[:1] == ["--repo"] and len(args) > 1:
        root, args = Path(args[1]).resolve(), args[2:]
    failed = 0

    def say(ok, text):
        nonlocal failed
        failed += not ok
        print(f"  {'ok  ' if ok else 'FAIL'} {text}")

    def warn(ok, text):
        print(f"  {'ok  ' if ok else 'warn'} {text}")

    if root:
        print(root)
        check_repo(root, say, warn)
    for url in args:
        print(url)
        try:
            check(url, say)
        except OSError as e:
            say(False, f"does not load: {e}")
    for extra in ("robots.txt", "sitemap.xml") if args else ():
        try:
            body, kind = get(urllib.parse.urljoin(args[0], "/" + extra))
            say(kind != "text/html", extra)
        except OSError:
            say(False, extra)
    print(f"{failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__) or 2)
