#!/usr/bin/env python3
"""Fit a multi-column HTML sheet to its pages at the largest font size with no overflow.

  fit_pages.py sheet.html --out sheet.pdf [--min 6] [--max 8.5] [--step 0.1]

The HTML must have one element with class "page" per printed side, each containing one element
with class "cols" (the column container), and must size its text from the CSS variable --fs
(see assets/sheet/sheet.template.html). For each page the script finds the largest --fs at which
the columns do not overflow, writes the sizes into a <style id="fit"> block in the file, and
prints the PDF.

Needs a Chromium-based browser (Chrome, Chromium or Edge). Set CHROME=/path/to/binary if it is
not found. Standard library only. Run with --self-check to test.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "chrome",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
PROBE = ("<script>document.title='FIT:'+[...document.querySelectorAll('.page')].map(p=>{"
         "const c=p.querySelector('.cols')||p;"
         "return Math.max(c.scrollWidth-c.clientWidth,c.scrollHeight-c.clientHeight,0)}).join(',')</script>")
FIT_BLOCK = re.compile(r'<style id="fit">.*?</style>\s*', re.S)


def find_browser():
    env = os.environ.get("CHROME")
    for c in ([env] if env else []) + CANDIDATES:
        path = c if os.path.isfile(c) else shutil.which(c)
        if path:
            return path
    sys.exit("No Chromium-based browser found. Install Chrome, Chromium or Edge, or set CHROME=/path/to/binary.")


def fit_style(sizes):
    rules = "".join(f".page:nth-of-type({i}){{--fs:{s:g}pt}}" for i, s in enumerate(sizes, 1))
    return f'<style id="fit">{rules}</style>\n'


def with_fit(html, sizes, probe=False):
    html = FIT_BLOCK.sub("", html)
    extra = fit_style(sizes) + (PROBE if probe else "")
    i = html.lower().rfind("</body>")
    return html[:i] + extra + html[i:] if i >= 0 else html + extra


def overflow(browser, src_path, html, sizes):
    """Overflow in px for each page when rendered with the given per-page sizes."""
    fd, tmp = tempfile.mkstemp(prefix=".fit-", suffix=".html", dir=os.path.dirname(src_path) or ".")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(with_fit(html, sizes, probe=True))
        dom = subprocess.run([browser, "--headless=new", "--disable-gpu", "--dump-dom", "file://" + os.path.abspath(tmp)],
                             capture_output=True, text=True, timeout=120).stdout
    finally:
        os.unlink(tmp)
    m = re.search(r"<title>FIT:([\d.,-]*)</title>", dom)
    if not m or not m.group(1):
        sys.exit('Could not measure the page. Does it contain elements with class "page"?')
    return [float(x) for x in m.group(1).split(",")]


def fit(browser, src_path, html, lo, hi, step):
    n = len(overflow(browser, src_path, html, []))
    best = [None] * n
    size = hi
    while size >= lo - 1e-9 and not all(best):
        size = round(size, 3)
        over = overflow(browser, src_path, html, [b or size for b in best])
        for i in range(n):
            if best[i] is None and over[i] <= 0.5:
                best[i] = size
        size -= step
    return best


def count_pdf_pages(path):
    with open(path, "rb") as f:
        return len(re.findall(rb"/Type\s*/Page(?![s])", f.read()))


def self_check():
    assert fit_style([7, 6.5]) == '<style id="fit">.page:nth-of-type(1){--fs:7pt}.page:nth-of-type(2){--fs:6.5pt}</style>\n'
    once = with_fit("<body><p>x</p></body>", [7])
    assert once.count('id="fit"') == 1 and with_fit(once, [6]).count('id="fit"') == 1
    browser = None
    for c in CANDIDATES:
        browser = c if os.path.isfile(c) else shutil.which(c)
        if browser:
            break
    if not browser:
        print("self-check passed (browser test skipped: no Chromium-based browser found)")
        return
    text = "<p>" + "word " * 900 + "</p>"
    html = ("<!doctype html><html><head><style>@page{size:A4;margin:0}body{margin:0}"
            ".page{--fs:8pt;width:210mm;height:297mm;padding:5mm;font:var(--fs)/1.2 Arial;overflow:hidden}"
            ".cols{column-count:3;column-gap:3mm;column-fill:auto;height:287mm}</style></head><body>"
            f'<div class="page"><div class="cols">{text * 4}</div></div>'
            f'<div class="page"><div class="cols">{text}</div></div></body></html>')
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "s.html")
        with open(src, "w") as f:
            f.write(html)
        sizes = fit(browser, src, html, 4, 12, 0.5)
        assert all(sizes), sizes
        assert sizes[0] < sizes[1], f"the fuller page should get the smaller font: {sizes}"
        assert max(overflow(browser, src, html, sizes)) <= 0.5
        bigger = [s + 1.5 for s in sizes]
        assert overflow(browser, src, html, bigger)[0] > 0.5, "a larger font on the full page should overflow"
    print(f"self-check passed (fitted sizes {sizes})")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html", nargs="?")
    ap.add_argument("--out", help="PDF to write (default: same name as the HTML)")
    ap.add_argument("--min", type=float, default=6.0, help="smallest font size to try, in pt")
    ap.add_argument("--max", type=float, default=8.5, help="largest font size to try, in pt")
    ap.add_argument("--step", type=float, default=0.1)
    ap.add_argument("--self-check", action="store_true")
    args = ap.parse_args(argv)
    if args.self_check:
        return self_check()
    if not args.html:
        ap.error("give the HTML file to fit")
    browser = find_browser()
    with open(args.html, encoding="utf-8") as f:
        html = f.read()
    sizes = fit(browser, args.html, html, args.min, args.max, args.step)
    for i, s in enumerate(sizes, 1):
        print(f"page {i}: " + (f"{s:g}pt" if s else f"does NOT fit even at {args.min:g}pt. Cut content from this page."))
    if not all(sizes):
        return 1
    with open(args.html, "w", encoding="utf-8") as f:
        f.write(with_fit(html, sizes))
    out = args.out or os.path.splitext(args.html)[0] + ".pdf"
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--print-to-pdf=" + os.path.abspath(out), "file://" + os.path.abspath(args.html)],
                   capture_output=True, timeout=180)
    pages = count_pdf_pages(out)
    print(f"wrote {out}: {pages} PDF pages for {len(sizes)} sheet sides" + ("" if pages == len(sizes) else "  <-- MISMATCH, check the output"))
    return 0 if pages == len(sizes) else 1


if __name__ == "__main__":
    sys.exit(main())
