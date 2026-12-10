# Gesher LLC: migration from Base44 to this repository

Original site: https://gesher.llc (built on Base44). Inventory taken 9 Dec 2026.
The live site and its DNS are untouched. Nothing here switches the domain.

## Status

- **Pages:** 29 of 29 routes rebuilt at the same paths (from the site's own sitemap).
- **Text:** every page's markup was produced by the live site's own code, so wording, tables and
  headings are unchanged. Seven pages were also compared word for word with the live pages
  (Home, About Us, Gallery, Contact Us, Hardwood, FR MDF, Cement Board): all identical.
- **Images:** 161 unique images. None are self-hosted yet, so the copy still shows them from
  the old addresses (nothing is broken). Run the **Fetch original images** action once to copy
  the 138 images Gesher uploaded into `media/`; the next build switches to them automatically.
- **Documents:** the site links no PDFs or other documents.
- **Layout:** same compiled stylesheet and markup as the original. Side-by-side screenshots are
  **not verified** yet, because no preview is deployed.
- **Ready to switch:** no. See open issues.

## How this copy is built

| Part | Source |
|---|---|
| `src/pages/*.html` | Each route as the original React app rendered it (taken from the live JavaScript bundle `assets/index-BPLUfgo-.js`) |
| `assets/site.css` | The original compiled stylesheet `assets/index-BZTriukQ.css`, unchanged |
| `assets/theme.css` | The original inline theme styles (gold colour, scrollbar) |
| `assets/site.js` | The interactive parts rewritten without a framework: Products menu, mobile menu, Gallery accordion, image viewer, forms |
| `src/gallery.json` | The Gallery's 7 sections, 39 sub-categories and image lists, taken from the original code |
| `src/assets.json` | Every image address and where it is stored here |
| `scripts/build.py` | Builds `site/` (one `Route.html` per path, so `/AboutUs` keeps working) plus sitemap, robots, manifest and 404 |
| `scripts/check.py` | Checks every route, internal link, image alt text, self-hosted file and page title |
| `scripts/fetch_media.py` | Downloads the original images byte for byte, with SHA-256 checksums in `media/CHECKSUMS.txt` |

Build locally: `python3 scripts/build.py && python3 scripts/check.py`, then serve `site/` with any
static server that maps `/Route` to `Route.html` (GitHub Pages, Netlify and Cloudflare Pages do).

## Route table and parity results

Result per check: pass, fail, or not verified.

| Path | Title | Main heading | Images on page | Text vs live | Links / routes | Images self-hosted | Layout (side by side) |
|---|---|---|---|---|---|---|---|
| / and /Home | Gesher LLC | (video hero, no heading) | 3 | pass (compared with live page) | pass | pending | not verified |
| /AboutUs | About Us \| Gesher LLC | About Us | 4 | pass (compared with live page) | pass | pending | not verified |
| /SawnTimber | Sawn Timber \| Gesher LLC | Sawn Timber | 4 | pass (from live site code) | pass | pending | not verified |
| /Hardwood | Hardwood \| Gesher LLC | Hardwood | 4 | pass (compared with live page) | pass | pending | not verified |
| /Softwood | Softwood \| Gesher LLC | Softwood (White Wood) | 4 | pass (from live site code) | pass | pending | not verified |
| /MDF | MDF \| Gesher LLC | MDF | 4 | pass (from live site code) | pass | pending | not verified |
| /PlainMDF | Plain MDF \| Gesher LLC | Plain MDF | 3 | pass (from live site code) | pass | pending | not verified |
| /MRMDF | MRMDF \| Gesher LLC | MR MDF | 3 | pass (from live site code) | pass | pending | not verified |
| /FRMDF | FRMDF \| Gesher LLC | FR MDF (Fire-Retardant) | 3 | pass (compared with live page) | pass | pending | not verified |
| /MelamineMDF | Melamine MDF \| Gesher LLC | Melamine MDF | 3 | pass (from live site code) | pass | pending | not verified |
| /JumboMDF | Jumbo MDF \| Gesher LLC | Jumbo MDF | 3 | pass (from live site code) | pass | pending | not verified |
| /Plywood | Plywood \| Gesher LLC | Plywood | 4 | pass (from live site code) | pass | pending | not verified |
| /CommercialPly | Commercial Ply \| Gesher LLC | Commercial Plywood | 3 | pass (from live site code) | pass | pending | not verified |
| /FilmfacedPly | Filmfaced Ply \| Gesher LLC | Filmfaced Plywood | 4 | pass (from live site code) | pass | pending | not verified |
| /BirchPly | Birch Ply \| Gesher LLC | Birch Plywood | 3 | pass (from live site code) | pass | pending | not verified |
| /FalcataPly | Falcata Ply \| Gesher LLC | Falcata Plywood | 3 | pass (from live site code) | pass | pending | not verified |
| /BendyPly | Bendy Ply \| Gesher LLC | Bendy Plywood | 3 | pass (from live site code) | pass | pending | not verified |
| /Chipboard | Chipboard \| Gesher LLC | Chipboard | 4 | pass (from live site code) | pass | pending | not verified |
| /SolidChipboard | Solid Chipboard \| Gesher LLC | Solid Chipboard | 4 | pass (from live site code) | pass | pending | not verified |
| /HollowChipboard | Hollow Chipboard \| Gesher LLC | Hollow Chipboard | 4 | pass (from live site code) | pass | pending | not verified |
| /Logs | Logs \| Gesher LLC | Logs | 4 | pass (from live site code) | pass | pending | not verified |
| /HardwoodLogs | Hardwood Logs \| Gesher LLC | Hardwood Logs | 4 | pass (from live site code) | pass | pending | not verified |
| /SoftwoodLogs | Softwood Logs \| Gesher LLC | Softwood Logs | 4 | pass (from live site code) | pass | pending | not verified |
| /OSB | OSB \| Gesher LLC | OSB (Oriented Strand Board) | 3 | pass (from live site code) | pass | pending | not verified |
| /CementBoard | Cement Board \| Gesher LLC | Cement Board | 4 | pass (compared with live page) | pass | pending | not verified |
| /Flooring | Flooring \| Gesher LLC | Flooring | 4 | pass (from live site code) | pass | pending | not verified |
| /Gallery | Gallery \| Gesher LLC | Gallery | 161 across 7 sections | pass (compared with live page) | pass | pending | not verified |
| /ImageViewer | Image Viewer \| Gesher LLC | Image Not Found | 3 | pass (from live site code) | pass | pending | not verified |
| /ContactUs | Contact Us \| Gesher LLC | Reach Us | 3 | pass (compared with live page) | pass | pending | not verified |

`/ImageViewer` takes `?url=` like the original. Old links that point at the old image addresses
still open. Without a valid address it shows the original "Image Not Found" view, which is also
used as the 404 page.

## Other checks

| Check | Result | Notes |
|---|---|---|
| Header, footer, Products menu (8 items, 16 sub-items), mobile menu | pass | Same links and labels; tested in a headless DOM |
| Gallery accordion and sub-category buttons | pass | Same default selections; image links go to `/ImageViewer` |
| Home video | pass | Same YouTube embed (VCAstmdDpqE, "Dubai Skyline") |
| Titles, description, Open Graph and Twitter tags, canonical, breadcrumbs | pass | Same values; titles follow the original rule (for example "FRMDF \| Gesher LLC") |
| Favicon, manifest, sitemap.xml, robots.txt | pass | Sitemap lists the same 29 paths |
| Image alt text | pass | Kept from the original |
| Contact form | changed | See open issue 2 |
| Newsletter form | changed | See open issue 2 |
| Analytics | removed | Base44 analytics and visitor tracking were builder features; nothing else was found |
| Fonts | pass | The original loads no web font; it falls back to system fonts, and so does this copy |
| Accessibility | partly | Added labels to the menu button and the newsletter field; contrast and zoom not verified |
| Layout at 390px and 1440px | not verified | Needs a preview deploy |

## Open issues

1. **Images not self-hosted yet.** This session's network could not reach the old image hosts.
   Run Actions > "Fetch original images" > Run workflow. It commits the 131 Gesher images that
   still exist on the old host. The first run (Dec 9) saved nothing because 7 images failed; the
   script now records those in `media/MISSING.txt` and commits the rest.
   **7 images are missing on the live site itself** (the old host answers 404). All 7 are in
   Gallery > MDF > "MR MDF", so that sub-category already shows broken pictures today. The copy
   keeps their original addresses, exactly like the live site:
   `53e92d5c6_MR-MDF-1.jpg`, `8b3e41a7d_MR-MDF-1-169x300.jpg`, `ccde9c71a_MR-MDF-2.jpg`,
   `02c6a5f84_MR-MDF-2-300x300.jpg`, `8989e1854_MR-MDF-3.jpg`, `bc31c4ebd_MR-MDF-3-300x225.jpg`,
   `68f6da068_MR-MDF-4.jpg`. If Gesher still has the original files, add them to `media/` with
   these names and the next build uses them.
2. **Forms.** On the live site the Contact form sends nothing: it waits one second and shows
   "Thank you for your message!". The newsletter box emails a welcome note through Base44's mail
   service. In this copy both open the visitor's email app addressed to info@gesher-llc.com, then show
   the same thank-you line. A form service (Formspree, Web3Forms, Netlify Forms) can replace that
   once someone chooses one.
3. **23 Gallery photos come from sohotimber.com**, another company's website, not from Gesher's own
   uploads (Red Meranti, Ash wood, Red Oak and Cherry wood). They are still shown from that site, as
   today. Copy them here only if Gesher has the right to use them (tick the option when running the
   image action).
4. **Preview and layout check.** The repo is private, so a GitHub Pages preview may need a paid
   GitHub plan; Netlify or Cloudflare Pages can host a private repo's preview for free.

## Switch plan (not started, needs approval)

1. All pages pass, including side-by-side layout, and Gesher (or Mark) approves the preview.
2. Save the current DNS records for gesher.llc here, word for word, as the rollback plan.
3. Add a `CNAME` file containing `gesher.llc`, point DNS at the new host, re-check all 29 paths on the
   real domain, and keep the Base44 site available until that check passes.
