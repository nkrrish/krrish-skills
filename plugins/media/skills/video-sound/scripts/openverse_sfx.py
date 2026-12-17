#!/usr/bin/env python3
"""Download CC0 sound-effect candidates from Openverse (Freesound) and log credits.

  python3 openverse_sfx.py "wet slap" --out audio/candidates [--n 3] [--max-sec 2]

One search per call, no key. Anonymous limits: 20 requests a minute, 200 a day.
Appends title, creator, licence and source link of each file to <out>/credits.txt.
Exit 0: files saved. Exit 1: nothing fits, or Openverse could not be reached.
"""
import argparse, json, re, sys, urllib.parse, urllib.request
from pathlib import Path

HEADERS = {"User-Agent": "openverse-client/1.0"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=40) as r:
        return r.read()


def fitting(results, max_sec):
    """CC0 only, whatever the search returned, and short enough. An unknown length does not fit."""
    return [r for r in results if r.get("license") == "cc0" and r.get("duration")
            and r["duration"] / 1000 <= max_sec and str(r.get("url", "")).startswith("https://")]


def clean(text):
    return re.sub(r"[\s|]+", " ", str(text or "unknown")).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query")
    ap.add_argument("--out", required=True)
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--max-sec", type=float, default=2.0)
    a = ap.parse_args()

    out = Path(a.out)
    slug = re.sub(r"[^a-z0-9]+", "-", a.query.lower()).strip("-") or "sound"
    params = dict(q=a.query, license="cc0", source="freesound", page_size=20)
    try:
        found = json.loads(get("https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode(params)))["results"]
        fits = fitting(found, a.max_sec)[: a.n]
        if not fits:
            print(f"no CC0 sound of {a.max_sec}s or less for {a.query!r}: try other words or a higher --max-sec")
            return 1
        out.mkdir(parents=True, exist_ok=True)
        for r in fits:
            f = out / f"{slug}-{r['id'][:8]}.mp3"
            if f.exists():
                print(f, "(already there)")
                continue
            f.write_bytes(get(r["url"]))
            with open(out / "credits.txt", "a", encoding="utf-8") as c:
                c.write(f"{f.name} | {clean(r.get('title'))} | {clean(r.get('creator'))} | CC0 | {r.get('foreign_landing_url')}\n")
            print(f, "|", clean(r.get("title")), "|", f"{r['duration'] / 1000:.2f}s")
    except (OSError, ValueError, KeyError) as e:
        wait = " (rate limit: wait, or reuse sounds you already have)" if getattr(e, "code", None) == 429 else ""
        print(f"Openverse failed: {e}{wait}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
