#!/usr/bin/env python3
"""Check links in a built static site, including #section anchors.

Copy of scripts/check_links.py in Barrios88/claude-code-accounting; keep the
two in step.

Standard library only, so it runs on a laptop and in GitHub Actions alike.

Internal links (relative, or absolute under --self-url) must point to a file
that exists, and any #fragment must match an id on that page. These are
errors: the script exits 1, which stops the deploy.

Links under a --cross-site prefix (the companion site) are fetched over the
network and their fragments checked too. Problems there are warnings, so one
site being down never blocks the other's deploy.

Other external links are not checked (too flaky to gate a deploy on).

    python3 scripts/check-links.py docs \
        --self-url https://johnmbarrios.com/barrios-skills/ \
        --cross-site https://johnmbarrios.com/claude-code-accounting/
"""

from __future__ import annotations

import argparse
import os
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin, urlsplit

LINK_ATTRS = {
    "a": "href", "link": "href", "img": "src", "script": "src",
    "source": "src", "track": "src", "video": "src", "iframe": "src",
}
SKIP_SCHEMES = ("mailto:", "tel:", "javascript:", "data:", "#")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[tuple[str, int]] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("id",):
            if a.get(key):
                self.ids.add(a[key])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        attr = LINK_ATTRS.get(tag)
        if attr and a.get(attr):
            # rel=preconnect/dns-prefetch hints are not navigable links
            if tag == "link" and a.get("rel", "") in ("preconnect", "dns-prefetch"):
                return
            self.links.append((a[attr].strip(), self.getpos()[0]))


def parse(path: Path) -> PageParser:
    p = PageParser()
    p.feed(path.read_text(encoding="utf-8", errors="replace"))
    return p


def resolve_local(root: Path, page: Path, target: str) -> Path:
    path = unquote(urlsplit(target).path)
    base = root if path.startswith("/") else page.parent
    out = (base / path.lstrip("/")).resolve() if path else page.resolve()
    if out.is_dir():
        out = out / "index.html"
    return out


def gh(kind: str, msg: str) -> None:
    """Print a GitHub Actions annotation when in CI, plain text otherwise."""
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::{kind}::{msg}")
    else:
        print(f"{kind.upper()}: {msg}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("root", type=Path, help="Built site folder (e.g. _site or docs)")
    ap.add_argument("--self-url", action="append", default=[],
                    help="Absolute URL prefix that maps to ROOT")
    ap.add_argument("--cross-site", action="append", default=[],
                    help="Companion-site URL prefix to fetch and check (warnings)")
    ap.add_argument("--ignore", action="append", default=[],
                    help="Substring of a link target to skip")
    args = ap.parse_args()

    root = args.root.resolve()
    pages = sorted(root.rglob("*.html"))
    cache: dict[Path, PageParser] = {}

    def ids_for(path: Path) -> set[str]:
        if path not in cache:
            cache[path] = parse(path)
        return cache[path].ids

    remote: dict[str, set[str] | str] = {}

    def remote_ids(url: str) -> set[str] | str:
        if url not in remote:
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "site-link-check"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    p = PageParser()
                    p.feed(resp.read().decode("utf-8", errors="replace"))
                    remote[url] = p.ids
            except (urllib.error.URLError, TimeoutError, ValueError) as e:
                remote[url] = f"could not fetch ({e})"
        return remote[url]

    errors = warnings = checked = 0
    for page in pages:
        rel = page.relative_to(root)
        for target, line in parse(page).links:
            if not target or target.startswith(SKIP_SCHEMES):
                if target.startswith("#") and len(target) > 1:
                    frag = unquote(target[1:])
                    checked += 1
                    if frag not in ids_for(page):
                        errors += 1
                        gh("error", f"{rel}:{line}: no #{frag} on this page")
                continue
            if any(s in target for s in args.ignore):
                continue
            url, frag = urldefrag(target)
            self_hit = next((s for s in args.self_url if url.startswith(s)), None)
            cross_hit = next((s for s in args.cross_site if url.startswith(s)), None)
            if self_hit:
                url = url[len(self_hit):] or "index.html"
            elif cross_hit:
                checked += 1
                ids = remote_ids(url)
                if isinstance(ids, str):
                    warnings += 1
                    gh("warning", f"{rel}:{line}: {target} {ids}")
                elif frag and unquote(frag) not in ids:
                    warnings += 1
                    gh("warning", f"{rel}:{line}: {target} has no #{frag}")
                continue
            elif urlsplit(url).scheme or url.startswith("//"):
                continue  # other external links: not checked
            checked += 1
            dest = resolve_local(root, page, url)
            try:
                dest.relative_to(root)
            except ValueError:
                errors += 1
                gh("error", f"{rel}:{line}: {target} points outside the site")
                continue
            if not dest.exists():
                errors += 1
                gh("error", f"{rel}:{line}: {target} -> missing {dest.relative_to(root)}")
            elif frag and dest.suffix == ".html" and unquote(frag) not in ids_for(dest):
                errors += 1
                gh("error", f"{rel}:{line}: {target} -> {dest.relative_to(root)} has no #{unquote(frag)}")

    print(f"Checked {checked} links on {len(pages)} pages: "
          f"{errors} error(s), {warnings} cross-site warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
