#!/usr/bin/env python3
"""Check that local links in HTML pages point at files that exist.

  check_links.py study-hub/            (every .html in the folder)
  check_links.py index.html page.html

Checks href and src attributes written in the HTML. Skips web links, anchors, mailto and data URLs.
Links built by JavaScript at run time are not seen: say so in your report if a page builds links in script.
Exits 1 if anything is missing. Standard library only. Run with --self-check to test.
"""
import os
import re
import sys
import tempfile
from urllib.parse import unquote

ATTR = re.compile(r'''(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)')''', re.I)
SKIP = ("http:", "https:", "mailto:", "tel:", "data:", "javascript:", "#")


def links(html):
    for m in ATTR.finditer(html):
        target = m.group(1) if m.group(1) is not None else m.group(2)
        if target and not target.lower().startswith(SKIP) and "${" not in target:
            yield target


def missing(page):
    base = os.path.dirname(os.path.abspath(page))
    with open(page, encoding="utf-8", errors="replace") as f:
        html = f.read()
    out = []
    for target in links(html):
        path = unquote(target.split("#", 1)[0].split("?", 1)[0])
        if path and not os.path.exists(os.path.join(base, path)):
            out.append(target)
    return out


def pages(args):
    for a in args:
        if os.path.isdir(a):
            for name in sorted(os.listdir(a)):
                if name.lower().endswith((".html", ".htm")):
                    yield os.path.join(a, name)
        else:
            yield a


def self_check():
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "a b.pdf"), "w").close()
        page = os.path.join(d, "p.html")
        with open(page, "w") as f:
            f.write('<a href="a%20b.pdf">ok</a><a href="gone.pdf">bad</a>'
                    '<a href="https://example.com">web</a><a href="#top">anchor</a><img src=\'x.png\'>')
        assert missing(page) == ["gone.pdf", "x.png"], missing(page)
        assert list(pages([d])) == [page]
    print("self-check passed")


def main(argv):
    if "--self-check" in argv:
        return self_check()
    if not argv:
        print(__doc__)
        return 2
    bad = 0
    for page in pages(argv):
        gone = missing(page)
        bad += len(gone)
        print(f"{page}: {'ok' if not gone else 'MISSING ' + ', '.join(gone)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
