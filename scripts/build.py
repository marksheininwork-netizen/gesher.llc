#!/usr/bin/env python3
"""Build the static Gesher LLC site into ./site.

Each page in src/pages is the exact markup the original site rendered for that route.
This script wraps it in the original <head> tags, points images at /media/... when the
file has been downloaded into ./media (scripts/fetch_media.py), and otherwise keeps the
original image address so nothing is ever broken.

Optional environment variable BASE_PATH (for example "/gesher-llc") prefixes every
internal link, for previews served from a sub-folder. Leave it empty on the real domain.
"""
import html
import json
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "site"
MEDIA = ROOT / "media"
DOMAIN = "https://gesher.llc"
BASE = os.environ.get("BASE_PATH", "").rstrip("/")

DESCRIPTION = ("Website for Gesher LLC-FZ. Timber company with an image gallery, "
               "information about different types, and contact info.")
OG_IMAGE_SRC = ("https://qtrypzzcjebvfcihiynt.supabase.co/storage/v1/object/public/base44-prod/"
                "public/697d1959ec09b851f1e90dd2/cc991fd24_IMG_0146.png")

ROUTES = [
    "Home", "AboutUs", "SawnTimber", "Hardwood", "Softwood", "MDF", "PlainMDF", "MRMDF",
    "FRMDF", "MelamineMDF", "JumboMDF", "Plywood", "CommercialPly", "FilmfacedPly",
    "BirchPly", "FalcataPly", "BendyPly", "Chipboard", "SolidChipboard", "HollowChipboard",
    "Logs", "HardwoodLogs", "SoftwoodLogs", "OSB", "CementBoard", "Flooring", "Gallery",
    "ImageViewer", "ContactUs",
]


def title_for(route):
    """Same rule the original site uses: split PascalCase words, then ' | Gesher LLC'."""
    if route == "Home":
        return "Gesher LLC"
    words = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", route)
    words = re.sub(r"([A-Z])([A-Z][a-z])", r"\1 \2", words)
    return f"{words} | Gesher LLC"


def load_assets():
    """Map every original image address to its self-hosted path, when downloaded."""
    mapping = {}
    for item in json.loads((SRC / "assets.json").read_text()):
        local_file = ROOT / item["local"].lstrip("/")
        if local_file.exists() and local_file.stat().st_size > 0:
            for src in item["sources"]:
                mapping[src] = BASE + item["local"]
    return mapping


def rewrite(markup, media_map):
    for src, local in media_map.items():
        markup = markup.replace(src, local)
        # Gallery links carry the address URL-encoded inside ?url=
        markup = markup.replace(
            "url=" + _enc(src), "url=" + _enc(local))
    # Internal links: href="/Route" -> href="{BASE}/Route"
    if BASE:
        markup = re.sub(r'href="/(?!/)', f'href="{BASE}/', markup)
    return markup


def _enc(u):
    from urllib.parse import quote
    return quote(u, safe="")


def head(route, media_map):
    t = title_for(route)
    path = "/" if route == "Home" else f"/{route}"
    canonical = DOMAIN + path
    favicon = media_map.get(OG_IMAGE_SRC, OG_IMAGE_SRC)
    og_image = (DOMAIN + "/media/cc991fd24_IMG_0146.png") if OG_IMAGE_SRC in media_map else (
        "https://qtrypzzcjebvfcihiynt.supabase.co/storage/v1/render/image/public/base44-prod/public/"
        "697d1959ec09b851f1e90dd2/cc991fd24_IMG_0146.png?width=1200&height=630&resize=contain")
    e = html.escape
    lines = [
        '<meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
        f"<title>{e(t)}</title>",
        f'<link rel="icon" type="image/png" href="{e(favicon)}">',
        f'<link rel="manifest" href="{BASE}/manifest.json">',
        f'<link rel="canonical" href="{canonical}">',
        f'<meta name="description" content="{e(DESCRIPTION)}">',
        f'<meta property="og:title" content="{e(t)}">',
        f'<meta property="og:description" content="{e(DESCRIPTION)}">',
        f'<meta property="og:url" content="{canonical}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Gesher LLC">',
        f'<meta property="og:image" content="{e(og_image)}">',
        f'<meta name="twitter:title" content="{e(t)}">',
        f'<meta name="twitter:description" content="{e(DESCRIPTION)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:url" content="{canonical}">',
        f'<meta name="twitter:image" content="{e(og_image)}">',
        '<meta name="mobile-web-app-capable" content="yes">',
        '<meta name="apple-mobile-web-app-status-bar-style" content="black">',
        '<meta name="apple-mobile-web-app-title" content="Gesher LLC">',
        "<script>document.documentElement.classList.add('anim')</script>",
        f'<link rel="stylesheet" href="{BASE}/assets/site.css">',
        f'<link rel="stylesheet" href="{BASE}/assets/theme.css">',
    ]
    if route != "Home":
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": route, "item": canonical}]}
        lines.append('<script type="application/ld+json">' + json.dumps(crumbs) + "</script>")
    return "\n  ".join(lines)


def page(route, media_map):
    body = (SRC / "pages" / f"{route}.html").read_text()
    body = rewrite(body, media_map)
    return (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n  " + head(route, media_map) +
        "\n</head>\n<body>\n<div id=\"root\">" + body + "</div>\n"
        f'<script>window.GESHER_BASE={json.dumps(BASE)};</script>\n'
        f'<script src="{BASE}/assets/site.js" defer></script>\n'
        "</body>\n</html>\n")


def main():
    media_map = load_assets()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for name in ("site.css", "theme.css", "site.js"):
        shutil.copy(ROOT / "assets" / name, OUT / "assets" / name)
    # Gallery data with self-hosted addresses where available
    gallery = json.loads((SRC / "gallery.json").read_text())
    for cat in gallery.values():
        for sub, imgs in cat["images"].items():
            cat["images"][sub] = [media_map.get(u, u) for u in imgs]
    (OUT / "assets" / "gallery.json").write_text(json.dumps(gallery))
    if MEDIA.exists():
        shutil.copytree(MEDIA, OUT / "media")
    for route in ROUTES:
        markup = page(route, media_map)
        # /Route is served from Route.html (GitHub Pages and most static hosts do this)
        (OUT / f"{route}.html").write_text(markup)
        if route == "Home":
            (OUT / "index.html").write_text(markup)
    # 404 page: same layout as the original "Image Not Found" view, which has the site chrome
    (OUT / "404.html").write_text(page("ImageViewer", media_map).replace(
        "<title>Image Viewer | Gesher LLC</title>", "<title>Gesher LLC</title>"))
    (OUT / "manifest.json").write_text(rewrite((SRC / "manifest.json").read_text(), media_map))
    urls = ["/"] + [f"/{r}" for r in ROUTES if r != "Home"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        pri = "1.0" if u == "/" else "0.8"
        sm.append(f"  <url><loc>{DOMAIN}{u}</loc><changefreq>weekly</changefreq><priority>{pri}</priority></url>")
    sm.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sm) + "\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    if (ROOT / "CNAME").exists():
        shutil.copy(ROOT / "CNAME", OUT / "CNAME")
    (OUT / ".nojekyll").write_text("")
    print(f"Built {len(ROUTES)} routes into {OUT} ({len(media_map)} image addresses self-hosted)")


if __name__ == "__main__":
    main()
