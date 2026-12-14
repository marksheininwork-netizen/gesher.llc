# gesher.llc — redesign

A new design for gesher.llc. Every original page is kept at the same address (`/`, `/Home`, `/AboutUs`, `/Gallery`,
`/ImageViewer`, `/ContactUs`, and all 24 product pages such as `/SawnTimber`, `/Hardwood`, `/PlainMDF`, `/Plywood`,
`/Logs`, `/OSB`, `/CementBoard`, `/Flooring`), with the same words and the same specification tables.
Layout and photos are new.

Kept from the original, unchanged:
- the GESHER LLC-FZ logo and favicon;
- the **Gallery**: the company's own photos of its stock, yard and saw mill (copied byte for byte from `media/`),
  in the same 7 sections and sub-categories, each opening in the Image Viewer;
- bank details on Contact Us (First Abu Dhabi Bank PJSC (FAB), SWIFT NBADAEAA), the newsletter sign-up, and the
  contact form (both open the visitor's email program addressed to info@gesher-llc.com, as on the original).

How to build: `python3 -I redesign/build.py` writes `redesign/dist/` (what gets hosted). For a preview under a
sub-path: `python3 -I redesign/build.py --base /gesher.llc`. Text is read from `redesign/content/`, tables and
Gallery lists from `src/`. `redesign/kit/` is the shared page kit used by all the redesigned sites. New photos are
free-licence Unsplash photos, listed with their photographers in `photo-credits.tsv`.

Differences from the original, on purpose:
- The Dubai skyline video at the top of the home page is replaced by a still photo.
- The Gallery leaves out 30 pictures that no longer exist anywhere: 23 linked from sohotimber.com (they return
  "not found" there, so they are broken on the live site too) and 7 MR MDF photos missing on the live site itself
  (see `media/MISSING.txt`).
- The home page now also shows the product range, a short About text and the yard / saw mill, all using wording
  from the site's own pages.
- Addresses typed in another letter case still reach the right page through `404.html`.

The live site and DNS are unchanged. The exact copy stays on `main`.
