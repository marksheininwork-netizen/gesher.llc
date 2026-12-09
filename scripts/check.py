#!/usr/bin/env python3
"""Check the built site: every route exists, every internal link resolves, every
self-hosted file is present, every image has alt text and every page keeps its title.
Prints one line per route and exits non-zero on any failure."""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "scripts"))
from build import ROUTES, title_for  # noqa: E402

REMOTE_IMAGE_HOSTS = {"qtrypzzcjebvfcihiynt.supabase.co", "base44.app", "sohotimber.com"}


class Collect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.imgs, self.title, self._t = [], [], "", False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("link",) and a.get("href") and a.get("rel") in ("stylesheet", "icon", "manifest"):
            self.links.append(a["href"])
        if tag == "script" and a.get("src"):
            self.links.append(a["src"])
        if tag == "img":
            self.imgs.append((a.get("src", ""), a.get("alt")))
        if tag == "title":
            self._t = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._t = False

    def handle_data(self, data):
        if self._t:
            self.title += data


def resolve(path):
    path = unquote(path.split("?")[0].split("#")[0])
    if path in ("", "/"):
        return SITE / "index.html"
    p = SITE / path.lstrip("/")
    if p.is_file():
        return p
    if (SITE / (path.lstrip("/") + ".html")).is_file():
        return SITE / (path.lstrip("/") + ".html")
    return None


def main():
    failures, remote_imgs, local_imgs = [], set(), set()
    gallery = json.loads((SITE / "assets" / "gallery.json").read_text())
    for cat in gallery.values():
        for imgs in cat["images"].values():
            for u in imgs:
                (remote_imgs if u.startswith("http") else local_imgs).add(u)
    for route in ROUTES:
        f = SITE / f"{route}.html"
        problems = []
        if not f.is_file():
            failures.append(f"/{route}: missing")
            print(f"FAIL /{route} missing")
            continue
        c = Collect()
        c.feed(f.read_text())
        if c.title.strip() != title_for(route):
            problems.append(f"title {c.title!r}")
        for href in c.links:
            u = urlparse(href)
            if u.scheme in ("http", "https", "mailto", "tel"):
                continue
            if resolve(href) is None:
                problems.append(f"broken link {href}")
        for src, alt in c.imgs:
            if not alt:
                problems.append(f"image without alt {src}")
            if src.startswith("http"):
                host = urlparse(src).hostname
                if host not in REMOTE_IMAGE_HOSTS:
                    problems.append(f"unexpected image host {src}")
                remote_imgs.add(src)
            else:
                local_imgs.add(src)
                if resolve(src) is None:
                    problems.append(f"missing image {src}")
        status = "PASS" if not problems else "FAIL"
        print(f"{status} /{route}" + ("" if not problems else ": " + "; ".join(problems[:5])))
        failures += [f"/{route}: {p}" for p in problems]
    for src in local_imgs:
        if resolve(src) is None:
            failures.append(f"gallery image missing {src}")
    print(f"\nImages self-hosted: {len(local_imgs)}; still loaded from the old hosts: {len(remote_imgs)}")
    if failures:
        print(f"\n{len(failures)} problem(s)")
        sys.exit(1)
    print("All routes, links and self-hosted files check out.")


if __name__ == "__main__":
    main()
