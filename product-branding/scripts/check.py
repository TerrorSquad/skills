#!/usr/bin/env python3
"""The public face of a deployed site: title, description, social image, icons, manifest. Stdlib only.

    python3 check.py https://example.com/ [more pages...]

Reads the HTML as served: tags a single-page app adds in the browser are not seen, by crawlers of social previews
either.
"""

import json
import struct
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser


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


def main(urls):
    failed = 0

    def say(ok, text):
        nonlocal failed
        failed += not ok
        print(f"  {'ok  ' if ok else 'FAIL'} {text}")

    for url in urls:
        print(url)
        try:
            check(url, say)
        except OSError as e:
            say(False, f"does not load: {e}")
    for extra in ("robots.txt", "sitemap.xml"):
        try:
            body, kind = get(urllib.parse.urljoin(urls[0], "/" + extra))
            say(kind != "text/html", extra)
        except OSError:
            say(False, extra)
    print(f"{failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__) or 2)
