#!/usr/bin/env python3
"""Download every image the original site uses into ./media, byte for byte.

Run by the "Fetch original images" GitHub Action (or locally with internet access).
By default it downloads only the images uploaded to the original site (Base44/Supabase
storage). Images the old site showed straight from sohotimber.com, another company's
website, are only downloaded with --include-third-party, once the owner confirms Gesher
may use them.
"""
import hashlib
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = json.loads((ROOT / "src" / "assets.json").read_text())
INCLUDE_THIRD_PARTY = "--include-third-party" in sys.argv


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "gesher-site-migration/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        ctype = r.headers.get("Content-Type", "")
        data = r.read()
    if not ctype.startswith("image/") or not data:
        raise ValueError(f"not an image ({ctype}, {len(data)} bytes)")
    return data


def main():
    ok, failed, missing, skipped = [], [], [], []
    for item in ASSETS:
        if not item["owned"] and not INCLUDE_THIRD_PARTY:
            skipped.append(item["local"])
            continue
        dest = ROOT / item["local"].lstrip("/")
        if dest.exists() and dest.stat().st_size > 0:
            ok.append((item["local"], dest.read_bytes()))
            continue
        data, err, gone = None, None, True
        for src in item["sources"]:
            for attempt in range(3):
                try:
                    data = get(src)
                    break
                except urllib.error.HTTPError as e:
                    err = f"{src}: HTTP {e.code}"
                    if e.code in (404, 410):
                        break  # the file no longer exists on the old host
                    gone = False
                    time.sleep(2 * (attempt + 1))
                except Exception as e:  # noqa: BLE001
                    err = f"{src}: {e}"
                    gone = False
                    time.sleep(2 * (attempt + 1))
            if data:
                break
        if data:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            ok.append((item["local"], data))
        elif gone:
            missing.append(f"{item['local']}  ({err})")
        else:
            failed.append(f"{item['local']}  ({err})")
    lines = [f"{hashlib.sha256(d).hexdigest()}  {len(d):>9}  {p}" for p, d in sorted(ok)]
    (ROOT / "media").mkdir(exist_ok=True)
    (ROOT / "media" / "CHECKSUMS.txt").write_text("\n".join(lines) + "\n")
    # Images the old host itself no longer has (404/410). The pages keep their original
    # address for these, exactly as the live site does, and they are listed here.
    (ROOT / "media" / "MISSING.txt").write_text(
        "".join(m + "\n" for m in missing) or "none\n")
    print(f"downloaded or present: {len(ok)}, missing on old site: {len(missing)}, "
          f"failed: {len(failed)}, skipped third-party: {len(skipped)}")
    for m in missing:
        print("MISSING ON OLD SITE", m)
    for f in failed:
        print("FAILED", f)
    # Fail only on errors that may be temporary, so what did download is still committed.
    sys.exit(1 if failed or not ok else 0)


if __name__ == "__main__":
    main()
