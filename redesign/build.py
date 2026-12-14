#!/usr/bin/env python3
"""Build the redesigned gesher.llc into redesign/dist.

Same pages at the same addresses and the same words (text from redesign/content, spec tables from
src/pages), with a new layout and new photos. Kept from the original: the GESHER LLC-FZ logo and
favicon, and the Gallery, which shows the company's own photos of its stock and sawmill.

    python3 -I redesign/build.py [--base /prefix]
"""
import json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "kit"))
import kit
from kit import e, icon, img, u, page, page_hero, cta_band, slugify, map_embed

EMAIL = "info@gesher-llc.com"
ADDRESS = "Business Center 1, M Floor, The Meydan Hotel, Nad Al Sheba, Dubai, U.A.E."
PRODUCTS = [  # (name, route, [(sub name, route)], photo) — the original Products menu
    ("Sawn Timber", "/SawnTimber", [("Hard Wood", "/Hardwood"), ("Soft Wood", "/Softwood")], "planks"),
    ("MDF", "/MDF", [("Plain", "/PlainMDF"), ("MR", "/MRMDF"), ("FR", "/FRMDF"), ("Melamine", "/MelamineMDF"), ("Jumbo", "/JumboMDF")], "board"),
    ("Ply", "/Plywood", [("Commercial", "/CommercialPly"), ("Filmfaced", "/FilmfacedPly"), ("Birch", "/BirchPly"), ("Falcata", "/FalcataPly"), ("Bendy", "/BendyPly")], "ply"),
    ("Chipboard", "/Chipboard", [("Solid", "/SolidChipboard"), ("Hollow", "/HollowChipboard")], "chip"),
    ("Logs", "/Logs", [("Hardwood", "/HardwoodLogs"), ("Softwood", "/SoftwoodLogs")], "logs"),
    ("OSB", "/OSB", [], "osb"),
    ("Cement Board", "/CementBoard", [], "board"),
    ("Flooring", "/Flooring", [], "flooring"),
]
PHOTO = {"SawnTimber": "planks", "Hardwood": "hardwood", "Softwood": "softwood", "MDF": "board", "PlainMDF": "board",
         "MRMDF": "board", "FRMDF": "board", "MelamineMDF": "board", "JumboMDF": "board", "Plywood": "ply",  # TODO ai MDF types
         "CommercialPly": "ply2", "FilmfacedPly": "filmply", "BirchPly": "plystack", "FalcataPly": "plyface", "BendyPly": "plystack",
         "Chipboard": "chip", "SolidChipboard": "chip", "HollowChipboard": "chip", "Logs": "logs", "HardwoodLogs": "logs2",
         "SoftwoodLogs": "forest", "OSB": "osb", "CementBoard": "board", "Flooring": "flooring"}  # TODO ai cement board, bendy ply
TITLE = {"MRMDF": "MRMDF", "FRMDF": "FRMDF", "MelamineMDF": "Melamine MDF", "JumboMDF": "Jumbo MDF", "PlainMDF": "Plain MDF",
         "CommercialPly": "Commercial Ply", "FilmfacedPly": "Filmfaced Ply", "BirchPly": "Birch Ply", "FalcataPly": "Falcata Ply",
         "BendyPly": "Bendy Ply", "SolidChipboard": "Solid Chipboard", "HollowChipboard": "Hollow Chipboard", "HardwoodLogs": "Hardwood Logs",
         "SoftwoodLogs": "Softwood Logs", "SawnTimber": "Sawn Timber", "CementBoard": "Cement Board"}
DESC = "Website for Gesher LLC-FZ. Timber company with an image gallery, information about different types, and contact info."

kit.CONFIG.update({
    "name": "Gesher LLC", "legal": "GESHER L.L.C-FZ", "domain": "https://gesher.llc",
    "out": os.path.join(HERE, "dist"), "static": os.path.join(HERE, "static"),
    "brand_text": False, "favicon": "/img/favicon.png", "email": EMAIL, "phones": [("+971551911764", "+971551911764", "")],
    "address": ADDRESS, "map_q": "The Meydan Hotel, Nad Al Sheba, Dubai",
    "cta": ("Contact Us", "/ContactUs"), "topbar_tag": "DUBAI · U.A.E.",
    "footer_about": "GENERATIONS OF TRUST, ROOTED IN QUALITY TIMBER.", "footer_note": "On Time, Every Time",
    "foot_big": "On Time, Every Time", "home_title": "Gesher LLC", "og_image": "img/og-image.png",
    "theme_css": """:root{--ink:#14261a;--ink-2:#1b3323;--ink-3:#24432e;--paper:#f6f3ee;--paper-2:#ece6dc;--line:#ddd4c6;
--accent:#a3262a;--accent-ink:#8a1f22;--accent-soft:#f6e3e1;--accent-light:#e6a07a;--glow:rgba(196,145,92,.32)}
.site-header .brand img.logo.wide{height:3.5rem;background:#fff;border-radius:8px;padding:.2rem .4rem}
.site-footer .brand img.logo.wide{background:#fff;padding:.5rem .8rem;border-radius:12px;height:4.4rem}
.spec{overflow-x:auto;border:1px solid var(--line);border-radius:var(--radius);background:var(--card);margin:2rem 0}
.spec table{width:100%;border-collapse:collapse;font-size:.95rem;min-width:34rem}
.spec th{background:var(--ink);color:#fff;text-align:left;font-family:var(--mono);font-size:.72rem;letter-spacing:.12em;padding:.9rem 1rem}
.spec td{padding:.8rem 1rem;border-top:1px solid var(--line);vertical-align:top}
.spec tr:nth-child(even) td{background:var(--paper)}
.species{display:grid;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:1rem}
.species .card h3{font-size:1.15rem}.species .card p{margin:.4rem 0 0;color:var(--muted)}
.group-h{display:flex;align-items:center;gap:1rem;margin:3rem 0 1.2rem}.group-h:after{content:"";flex:1;height:1px;background:var(--line)}
.sub-links{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1.5rem}
.sub-links a{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:.55rem 1rem;text-decoration:none;font-weight:600;color:inherit}
.sub-links a:hover{border-color:var(--accent);color:var(--accent)}
.gal details{border:1px solid var(--line);border-radius:var(--radius);background:var(--card);margin-bottom:1rem}
.gal summary{cursor:pointer;padding:1.3rem 1.5rem;font-family:var(--display);font-weight:800;font-size:1.35rem;display:flex;justify-content:space-between;align-items:center;list-style:none}
.gal summary::-webkit-details-marker{display:none}.gal summary span{font-family:var(--mono);font-size:.75rem;color:var(--muted);font-weight:500}
.gal .inner{padding:0 1.5rem 1.5rem}.gal h3{font-size:1rem;margin:1.6rem 0 .8rem}
.thumbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(10rem,1fr));gap:.6rem}
.thumbs a{display:block;aspect-ratio:1;overflow:hidden;border-radius:10px;background:var(--paper-2)}
.thumbs img{width:100%;height:100%;object-fit:cover;transition:transform .4s}.thumbs a:hover img{transform:scale(1.06)}
.own-strip{display:grid;grid-template-columns:repeat(5,1fr);gap:.6rem}.own-strip img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:12px}
.viewer-img{max-width:100%;max-height:78vh;display:block;margin:0 auto;border-radius:var(--radius);box-shadow:var(--shadow)}
.newsletter{margin-top:1.4rem}.newsletter label{display:block;font-family:var(--mono);font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;opacity:.75;margin-bottom:.5rem}
.newsletter .row{display:flex;gap:.4rem}.newsletter input{flex:1;min-width:0;padding:.7rem .9rem;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.06);color:#fff;font:inherit}
.newsletter button svg{width:1.1rem;height:1.1rem}.newsletter button{border:0;color:#fff;border-radius:10px;background:var(--accent);color:#fff;font-weight:700;padding:0 1rem;cursor:pointer}
.newsletter .ok{color:#9be3a8;font-size:.9rem;margin:.5rem 0 0}
@media(max-width:860px){.own-strip{grid-template-columns:repeat(2,1fr)}.own-strip img:nth-child(5){display:none}}""",
})
kit.setup(sys.argv)
kit.CONFIG["logo_html"] = f'<img class="logo wide" src="{u("/img/logo.png")}" alt="GESHER LLC-FZ">'
kit.CONFIG["nav"] = [
    ("Home", "/"), ("About Us", "/AboutUs"),
    ("Products", [(n, [(f"All {n}" if subs else n, r, "")] + [(s, sr, "") for s, sr in subs]) for n, r, subs, _ in PRODUCTS], "mega"),
    ("Gallery", "/Gallery"), ("Contact Us", "/ContactUs"),
]
kit.CONFIG["footer_cols"] = [
    ("Quick Links", [("Home", "/"), ("About Us", "/AboutUs"), ("Gallery", "/Gallery"), ("Contact Us", "/ContactUs")]),
    ("Products", [(n, r) for n, r, _, _ in PRODUCTS]),
]
kit.CONFIG["footer_extra"] = f'''<form class="newsletter" data-newsletter novalidate><label for="nl-email">Newsletter — stay up to date with our latest news.</label>
<div class="row"><input id="nl-email" type="email" placeholder="Your email" required><button type="submit" aria-label="Subscribe">{icon("arrow")}</button></div><p class="ok" hidden>Thank you for subscribing!</p></form>'''

C = os.path.join(HERE, "content")


def read(name):
    with open(os.path.join(C, name + ".md"), encoding="utf-8") as f:
        return [l.strip() for l in f.read().split("\n") if l.strip() and not l.startswith("[img:") and not l.startswith("|")]


def table(name):
    with open(os.path.join(REPO, "src", "pages", name + ".html"), encoding="utf-8") as f:
        m = re.search(r"<table.*?</table>", f.read(), re.S)
    if not m:
        return ""
    t = re.sub(r' (class|style)="[^"]*"', "", m.group(0))
    return f'<div class="spec">{t}</div>'


def parse(name):
    """Title, intro paragraphs, and [(group, [(card title, [lines])])] from a page's text."""
    L = read(name)
    title = L[0][2:]
    intro, groups = [], []
    for x in L[1:]:
        if x.startswith("## "):
            groups.append((x[3:], []))
        elif x.startswith("### "):
            if not groups:
                groups.append(("", []))
            groups[-1][1].append((x[4:], []))
        elif groups and groups[-1][1]:
            groups[-1][1][-1][1].append(x)
        else:
            intro.append(x)
    return title, intro, groups


def find_product(route):
    for n, r, subs, _ in PRODUCTS:
        if r == route:
            return n, r, subs
        for s, sr in subs:
            if sr == route:
                return n, r, subs
    return None


def card_link(title, subs):
    t = title.lower()
    for s, sr in subs:
        if t.startswith(s.lower().replace("filmfaced", "film-faced")) or s.lower() in t.split(" ("):
            return sr
    return None


# ---------------------------------------------------------------- product pages
SHORT = {}
for name, photo in PHOTO.items():
    title, intro, groups = parse(name)
    SHORT[name] = intro[0].split(". ")[0].rstrip(".") + "."
    route = "/" + name
    fam = find_product(route)
    subs = fam[2] if fam and fam[1] == route else []
    crumbs = [("Home", "/")]
    if fam and fam[1] != route:
        crumbs.append((fam[0], fam[1]))
    crumbs.append((title, None))
    body = page_hero(title, "", photo, title, crumbs, label="Products" if not fam or fam[1] == route else fam[0])
    paras = "".join(f'<p class="lead">{e(p)}</p>' if k == 0 else f"<p>{e(p)}</p>" for k, p in enumerate(intro))
    side = ""
    if subs:
        side = '<div class="card rv"><span class="idx">IN THIS RANGE</span><ul class="checks">' + "".join(f'<li><a href="{u(sr)}">{e(s)}</a></li>' for s, sr in subs) + "</ul></div>"
    elif fam and fam[1] != route:
        sib = [(s, sr) for s, sr in fam[2] if sr != route]
        side = f'<div class="card rv"><span class="idx">MORE {e(fam[0].upper())}</span><ul class="checks">' + "".join(f'<li><a href="{u(sr)}">{e(s)}</a></li>' for s, sr in sib) + f'</ul><p style="margin-top:1rem"><a class="arrow-link" href="{u(fam[1])}">All {e(fam[0])} {icon("arrow")}</a></p></div>'
    else:
        side = f'<div class="card rv"><span class="idx">VISIT OUR YARD</span><p>{e(ADDRESS)}</p><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="tel:+971551911764">+971551911764</a></p></div>'
    body += f'<section class="section"><div class="wrap split" style="align-items:start;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr)"><div class="rv">{paras}{table(name)}</div><aside>{side}</aside></div></section>'
    if groups:
        inner = ""
        for g, cards in groups:
            if g:
                inner += f'<div class="group-h"><span class="label" style="margin:0">{e(g)}</span></div>'
            cs = ""
            for ct, lines in cards:
                href = card_link(ct, subs) if subs else None
                ps = "".join(f"<p>{e(x)}</p>" for x in lines)
                more = f'<span class="arrow-link" style="margin-top:.8rem">View {e(ct)} {icon("arrow")}</span>' if href else ""
                tag = ("a", f' href="{u(href)}" style="text-decoration:none;color:inherit"') if href else ("div", "")
                cs += f'<{tag[0]} class="card rv"{tag[1]}><h3>{e(ct)}</h3>{ps}{more}</{tag[0]}>'
            inner += f'<div class="species">{cs}</div>'
        body += f'<section class="section alt"><div class="wrap">{inner}</div></section>'
    body += cta_band("Looking for a specific size or grade?", "Visit our yard in Dubai or send us your requirements — we will get back to you soon.", [("/ContactUs", "Contact Us"), ("/Gallery", "See the Gallery")])
    page(name, TITLE.get(name, title), DESC, body, active="Products", keywords=" ".join(c for _, cs in groups for c, _ in cs), og_image=photo + ".jpg")

# ---------------------------------------------------------------- gallery (the company's own photos, kept)
with open(os.path.join(REPO, "src", "gallery.json"), encoding="utf-8") as f:
    G = json.load(f)
with open(os.path.join(REPO, "src", "assets.json"), encoding="utf-8") as f:
    LOCAL = {s: a["local"] for a in json.load(f) if a.get("owned") for s in a["sources"]}
with open(os.path.join(REPO, "media", "MISSING.txt"), encoding="utf-8") as f:
    MISSING = {l.split()[0] for l in f if l.strip()}
MEDIA_OUT = os.path.join(kit.CONFIG["out"], "media")
os.makedirs(MEDIA_OUT, exist_ok=True)


def gsrc(url):
    """Local copy of a gallery image if the company owns it; None if it no longer exists anywhere."""
    for k in (url, url.replace("https://qtrypzzcjebvfcihiynt.supabase.co/storage/v1/object/public/base44-prod/public/697d1959ec09b851f1e90dd2/",
                                   "https://base44.app/api/apps/697d1959ec09b851f1e90dd2/files/public/697d1959ec09b851f1e90dd2/")):
        if k in LOCAL:
            loc = LOCAL[k]
            if loc in MISSING:
                return None
            shutil.copy2(os.path.join(REPO, loc.lstrip("/")), os.path.join(MEDIA_OUT, os.path.basename(loc)))
            return u(loc)
    return None  # third-party photo (sohotimber.com): gone, 404 there and on the live site


secs, own = "", []
for k, (sec, data) in enumerate(G.items()):
    inner, n = "", 0
    for sub in data["subcategories"]:
        thumbs = ""
        for i, src in enumerate(data["images"].get(sub, [])):
            s = gsrc(src)
            if not s:
                continue
            n += 1
            alt = f"{sec} - {sub} {i + 1}"
            if sec == "Saw Mill":
                own.append((s, alt))
            thumbs += f'<a href="{u("/ImageViewer")}?url={e(s)}"><img src="{e(s)}" alt="{e(alt)}" loading="lazy"></a>'
        if thumbs:
            inner += f'<h3>{e(sub)}</h3><div class="thumbs">{thumbs}</div>'
    secs += f'<details{" open" if k == 0 else ""}><summary>{e(sec)} <span>{n} PHOTOS</span></summary><div class="inner">{inner}</div></details>'
body = page_hero("Gallery", "Photos of our stock, yard and saw mill.", None, "", [("Home", "/"), ("Gallery", None)], label="Our Products")
body += f'<section class="section"><div class="wrap gal">{secs}</div></section>'
page("Gallery", "Gallery", DESC, body, keywords="gallery photos", featured=True)

body = f'''<section class="page-hero plain"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{u("/")}">Home</a> <span>/</span> <a href="{u("/Gallery")}">Gallery</a></nav><h1 id="iv-title">Image Not Found</h1></div></section>
<section class="section"><div class="wrap"><div id="iv"></div><p style="text-align:center;margin-top:2rem"><a class="btn" href="{u("/Gallery")}">Back to Gallery {icon("arrow")}</a></p></div></section>
<script>(function(){{var s=new URLSearchParams(location.search).get("url")||"";var ok=s.indexOf({json.dumps(u("/media/"))})===0&&!/[<>"]/.test(s);
if(!ok)return;var i=document.createElement("img");i.className="viewer-img";i.alt="Gallery photo";i.src=s;document.getElementById("iv").appendChild(i);document.getElementById("iv-title").textContent="Gallery";}})();</script>'''
page("ImageViewer", "Gallery", DESC, body, active="Gallery")

# ---------------------------------------------------------------- About
A = read("AboutUs")
body = page_hero("About Us", "GENERATIONS OF TRUST, ROOTED IN QUALITY TIMBER.", "yard", "Stacked timber in a yard", [("Home", "/"), ("About Us", None)], label="Gesher L.L.C-FZ")
body += f'''<section class="section"><div class="wrap split" style="align-items:start">
  <div class="rv"><div class="logo-feature" style="background:#fff;border-radius:var(--radius);padding:2rem;border:1px solid var(--line)"><img src="{u("/img/logo.png")}" alt="GESHER LLC-FZ" style="width:100%;height:auto"></div></div>
  <div class="rv">{"".join(f'<p class="lead">{e(p)}</p>' if k == 0 else f"<p>{e(p)}</p>" for k, p in enumerate(A[1:]))}</div>
</div></section>
<section class="section alt"><div class="wrap"><div class="section-head"><div><span class="label">Our Products</span><h2>From our yard</h2></div><p></p></div>
<div class="grid g4">{"".join(f'<a class="svc rv" href="{u(r)}"><figure>{img(p, n, "(max-width: 600px) 100vw, 25vw")}</figure><div class="body"><h3>{e(n)}</h3><span class="arrow-link">Learn more {icon("arrow")}</span></div></a>' for n, r, _, p in PRODUCTS)}</div></div></section>'''
page("AboutUs", "About Us", DESC, body, keywords="about company yard sawmill", featured=True, og_image="yard.jpg")

# ---------------------------------------------------------------- Contact
body = page_hero("Reach Us", "", "hero", "Dubai skyline", [("Home", "/"), ("Contact Us", None)], label="Contact Us")
body += f'''<section class="section"><div class="wrap split" style="align-items:start">
  <div><div class="card rv"><span class="idx">HEAD OFFICE</span><h3>GESHER L.L.C-FZ</h3><p>{e(ADDRESS)}</p>
    <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Phone: <a href="tel:+971551911764">+971551911764</a></p>
    <p style="margin-top:1.2rem"><b>First Abu Dhabi Bank PJSC (FAB)</b><br><span class="mono">SWIFT: NBADAEAA</span></p></div>
    {map_embed()}</div>
  <div class="form-card"><div class="form-body"><h3 style="font-size:1.6rem">Send us a message</h3><form id="contact-form" novalidate>
    <input type="hidden" name="subject" value="Website enquiry">
    <div class="field"><label for="c-name">Name <i>*</i></label><input id="c-name" name="name" required autocomplete="name"></div>
    <div class="field"><label for="c-email">Email <i>*</i></label><input id="c-email" name="email" type="email" required autocomplete="email"></div>
    <div class="field"><label for="c-msg">Message <i>*</i></label><textarea id="c-msg" name="message" required></textarea></div>
    <button class="btn" type="submit">Send {icon("arrow")}</button>
    <p class="form-note">Sending opens your email program with your message addressed to {EMAIL}.</p></form></div>
    <div class="form-done" role="status">{icon("check")}<h3>Thank you</h3><p>Thank you for your message! We'll get back to you soon.</p></div></div>
</div></section>'''
page("ContactUs", "Contact Us", DESC, body, keywords="contact address email bank swift dubai", featured=True)

# ---------------------------------------------------------------- Home
logs_intro = parse("Logs")[1]
cards = "".join(f'''<a class="svc rv" href="{u(r)}"><figure>{img(p, n, "(max-width: 600px) 100vw, (max-width: 1080px) 50vw, 25vw")}</figure><div class="body"><span class="idx">{k + 1:02d}</span><h3>{e(n)}</h3><p>{e(SHORT.get(r[1:], ""))}</p><span class="arrow-link">Learn more {icon("arrow")}</span></div></a>''' for k, (n, r, _, p) in enumerate(PRODUCTS))
strip = "".join(f'<img src="{e(s)}" alt="{e(a)}" loading="lazy">' for s, a in own[:5])
body = f'''<section class="hero">{img("hero", "Dubai skyline across the water", eager=True)}<div class="wrap">
  <span class="label">Gesher L.L.C-FZ · Dubai</span>
  <h1>Generations of trust, <em>rooted in quality timber.</em></h1>
  <p class="lead">{e(SHORT["SawnTimber"].replace("Sawn timber, encompassing both hardwood and softwood (White Wood), is", "Sawn timber is"))}</p>
  <div class="btn-row"><a class="btn" href="{u("/SawnTimber")}">Our Products {icon("arrow")}</a><a class="btn ghost" href="{u("/ContactUs")}">Contact Us</a></div>
</div></section>
<section class="section"><div class="wrap split">
  <div class="rv"><span class="label">About Us</span><h2>On Time, Every Time</h2><p class="lead">{e(A[1].split(", all tailored")[0])}.</p>
    <a class="arrow-link" href="{u("/AboutUs")}">More about us {icon("arrow")}</a></div>
  <div class="photo tall rv">{img("yard", "Stacked timber", "(max-width: 860px) 100vw, 50vw")}</div>
</div></section>
<section class="section alt"><div class="wrap"><div class="section-head"><div><span class="label">Products</span><h2>Our product range</h2></div><p></p></div><div class="grid g4">{cards}</div></div></section>
<section class="section dark"><div class="wrap split">
  <div class="rv"><span class="label">17,000 m² yard · saw mill</span><h2>Logs, cut to your specification</h2><p class="lead">{e(logs_intro[0])}</p>
    <a class="btn" href="{u("/Logs")}">Logs {icon("arrow")}</a></div>
  <div class="rv"><p style="color:rgba(255,255,255,.8)">{e(logs_intro[1])}</p><div class="own-strip" style="margin-top:1.5rem">{strip}</div>
    <p style="margin-top:1rem"><a class="arrow-link" href="{u("/Gallery")}">See the Gallery {icon("arrow")}</a></p></div>
</div></section>
{cta_band("Visit us", ADDRESS, [("/ContactUs", "Contact Us"), ("mailto:" + EMAIL, EMAIL)])}'''
page("", "Gesher LLC", DESC, body, active="/", aliases=("Home",), featured=True)

kit.finish()
