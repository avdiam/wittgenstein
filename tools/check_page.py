#!/usr/bin/env python3
"""Check the generated pages in docs/ as a browser lays them out.

Two kinds of check, both scripted so that a visual check after a round of
edits is one command:

1. Static, on the HTML itself: carriage returns, duplicate ids, links to
   anchors or local files that do not exist, images without a file or an
   alt text, Markdown markers that reached the page, and quotation marks or
   brackets that do not close inside their paragraph.
2. Layout, in headless Chrome: every tab of every page is opened at four
   widths (320, 390, 820 and 1280 px) and measured for content wider than
   the screen, images that did not load and figures without a size. Tables
   that scroll sideways inside their frame are listed, not counted as faults.

Usage:
    python tools/check_page.py                    # the three pages, both checks
    python tools/check_page.py essay.html         # one page
    python tools/check_page.py --static           # no Chrome
    python tools/check_page.py --widths 360,375   # other widths
    python tools/check_page.py --shot "essay.html; tab=timeline; text=1948; w=390; dark"

Exit code 0 means no fault was found. A --shot writes a PNG of one place on
a page and prints its path; give it once for each picture. Its fields, after
the page: tab=NAME, id=ELEMENT_ID or text=START OF A PARAGRAPH (the place to
scroll to), w=WIDTH, h=HEIGHT, dark. Pictures go to --out (default: a folder
in the system's temporary directory).

What this cannot see: hyphenation (headless Chrome has no dictionaries, so
justified lines look looser than on a phone), smooth scrolling and the
highlight of the section being read (neither advances under Chrome's virtual
time), and anything about the wording. It needs Google Chrome (or set the
CHROME environment variable to its path) and, for the web fonts, a network
connection. It is not part of build_all.py.
"""
import argparse
import functools
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
WIDTHS = (320, 390, 820, 1280)
HARNESS_PATH = "/__check_page__.html"

# For each page: its tabs, and the page's own function that shows one.
# "routes": links that the page's script resolves and that have no element of
# their own (build_html.py checks their targets when it writes them).
# "allow": marks that the page prints on purpose (an asterisk explained in the
# text, a table column headed «#»).
PAGES = {
    "index.html": {"tabs": [], "switch": None},
    "essay.html": {"tabs": ["text", "timeline", "glossary", "sources"], "switch": "showTab"},
    "essay-en.html": {"tabs": ["text", "timeline", "glossary", "sources"], "switch": "showTab"},
    "tractatus.html": {"tabs": ["master", "tree", "logic", "visual", "science", "philosophers"],
                       "switch": "switchMainTab",
                       "routes": r"(phil-|concept-|tab=)",
                       "allow": ("asterisk", "heading marker")},
}


# ---------------------------------------------------------------- static ---

class VisibleText(HTMLParser):
    """The text a reader sees: no scripts, styles or drawings."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.chunks.append(data)


MARKDOWN_LEFTOVERS = {
    "double asterisk": r"\*\*",
    "asterisk": r"\*",
    "Markdown link": r"\]\(",
    "backtick": r"`",
    "heading marker": r"(?m)^\s*#{1,6}\s",
    "empty guillemets": r"«\s*»",
}
PAIRS = (("«", "»"), ("(", ")"), ("[", "]"))


def static_check(name):
    """Return the list of faults found in the HTML of one page."""
    path = DOCS / name
    with open(path, encoding="utf-8", newline="") as fh:
        s = fh.read()
    faults = []
    if "\r" in s:
        faults.append(f"{s.count(chr(13))} carriage returns (the file must use LF)")

    ids = re.findall(r'\sid="([^"]+)"', s)
    dup = sorted(k for k, v in Counter(ids).items() if v > 1)
    if dup:
        faults.append(f"duplicate ids: {dup}")
    known = set(ids) | set(PAGES[name]["tabs"])
    routes = PAGES[name].get("routes")
    missing = sorted({h for h in re.findall(r'href="#([^"]+)"', s)
                      if h not in known and not (routes and re.match(routes, h))})
    if missing:
        faults.append(f"links to anchors that do not exist: {missing}")

    for tag in re.findall(r"<img\b[^>]*>", s):
        src = re.search(r'\ssrc="([^"]+)"', tag)
        if not src:
            faults.append(f"image without src: {tag[:80]}")
        elif not re.match(r"(https?:|data:)", src.group(1)) and not (DOCS / src.group(1)).exists():
            faults.append(f"image file missing: {src.group(1)}")
        if ' alt="' not in tag:
            faults.append(f"image without alt text: {tag[:80]}")
    local = re.findall(r'href="([^"#:?]+\.(?:html|docx|pdf|md))(?:#[^"]*)?"', s)
    gone = sorted({x for x in local if not (DOCS / x).exists()})
    if gone:
        faults.append(f"links to local files that do not exist: {gone}")

    parser = VisibleText()
    parser.feed(s)
    text = "".join(parser.chunks)
    for label, pattern in MARKDOWN_LEFTOVERS.items():
        if label in PAGES[name].get("allow", ()):
            continue
        hits = [text[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")
                for m in re.finditer(pattern, text)]
        if hits:
            faults.append(f"{label} in the visible text, {len(hits)} time(s): «{hits[0].strip()}»")

    for tag, inner in re.findall(r"<(p|li|td|h[1-4]|figcaption)\b[^>]*>(.*?)</\1>", s, flags=re.S):
        if "<svg" in inner or "<table" in inner or 'class="katex' in inner:
            continue
        plain = re.sub(r"<[^>]+>", "", inner)
        # German text opens with „ and closes with “; English opens with “.
        quotes = ("„", "“") if "„" in plain else ("“", "”")
        for opening, closing in PAIRS + (quotes,):
            if plain.count(opening) != plain.count(closing):
                faults.append(f"{opening}{closing} not balanced in <{tag}>: «{plain.strip()[:70]}»")
    return faults


# ---------------------------------------------------------------- layout ---

HARNESS = r"""<!doctype html>
<html><head><meta charset="utf-8"><title>check_page</title>
<style>
html,body{margin:0;background:#888;}
iframe{border:0;background:#fff;display:block;}
pre{margin:0;}
</style></head><body>
<div id="row"></div><pre id="out"></pre>
<script>
var CFG = __CFG__;
var results = [], pending = CFG.frames.length;
function finish() {
  pending--;
  if (pending === 0) document.getElementById('out').textContent = 'CHECKRESULT' + encodeURIComponent(JSON.stringify(results)) + 'CHECKEND';
}
function snippet(el) { return (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 70); }

/* An element wider than the screen is a fault unless something on the way up
   clips or scrolls it, or it is laid out apart from the page (a drawer). */
function contained(w, d, el) {
  for (var a = el; a && a !== d.documentElement; a = a.parentElement) {
    var cs = w.getComputedStyle(a);
    if (cs.position === 'fixed') return true;
    if (a !== el && (cs.overflowX === 'auto' || cs.overflowX === 'scroll' || cs.overflowX === 'hidden' || cs.overflowX === 'clip')) return true;
  }
  return false;
}

function audit(w, d, f) {
  var res = { w: f.w, tab: f.tab || '' };
  var cw = d.documentElement.clientWidth;
  res.clientW = cw;
  res.docScrollW = d.documentElement.scrollWidth;
  var wide = [], els = d.body.querySelectorAll('*');
  for (var i = 0; i < els.length; i++) {
    var el = els[i], r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) continue;  /* not shown (a hidden tab) */
    if (r.right <= 0) continue;  /* parked off the left edge on purpose: a skip link */
    if ((r.right > cw + 1 || r.left < -1) && !contained(w, d, el)) {
      if (wide.length < 12) wide.push({ tag: el.tagName.toLowerCase(), id: el.id || '', left: Math.round(r.left), right: Math.round(r.right), text: snippet(el) });
      i += el.querySelectorAll('*').length;  /* its descendants would repeat it */
    }
  }
  res.wide = wide;
  /* The page scrolls sideways but no element was found: list the elements
     whose right edge is where the scrolling ends, with what they sit in. */
  res.suspects = [];
  if (res.docScrollW > cw + 1 && wide.length === 0) {
    var far = [];
    for (var j = 0; j < els.length; j++) {
      var e2 = els[j], r2 = e2.getBoundingClientRect();
      if (Math.abs(r2.right - res.docScrollW) <= 2 && (r2.width > 0 || r2.height > 0)) far.push({ el: e2, right: r2.right, left: r2.left, h: r2.height });
    }
    far.slice(0, 6).forEach(function (x) {
      var cs = w.getComputedStyle(x.el), chain = [];
      for (var a = x.el.parentElement; a && a !== d.body && chain.length < 4; a = a.parentElement) {
        chain.push(a.tagName.toLowerCase() + (a.id ? '#' + a.id : '') + (a.className && typeof a.className === 'string' ? '.' + a.className.split(' ')[0] : ''));
      }
      res.suspects.push({ tag: x.el.tagName.toLowerCase(), id: x.el.id || '', cls: typeof x.el.className === 'string' ? x.el.className.slice(0, 50) : '', left: Math.round(x.left), right: Math.round(x.right), h: Math.round(x.h), position: cs.position, inside: chain.join(' < '), text: snippet(x.el).slice(0, 40) });
    });
  }
  var scrolling = [];
  d.querySelectorAll('table').forEach(function (t) {
    if (t.getBoundingClientRect().width === 0) return;
    for (var a = t.parentElement; a && a !== d.body; a = a.parentElement) {
      var ox = w.getComputedStyle(a).overflowX;
      if (ox === 'auto' || ox === 'scroll') {
        if (a.scrollWidth > a.clientWidth + 1) scrolling.push({ scrollW: a.scrollWidth, clientW: a.clientWidth, text: snippet(t).slice(0, 40) });
        break;
      }
    }
  });
  res.scrolling = scrolling;
  var broken = [];
  d.querySelectorAll('img').forEach(function (im) {
    if (!im.complete || im.naturalWidth === 0) broken.push(im.getAttribute('src'));
  });
  res.broken = broken;
  var figures = [];
  d.querySelectorAll('figure').forEach(function (fg) {
    if (fg.getBoundingClientRect().width === 0) return;
    var inner = fg.querySelector('svg, img, canvas, table, pre');
    if (!inner) { figures.push({ problem: 'empty', text: snippet(fg) }); return; }
    var ri = inner.getBoundingClientRect();
    if (ri.width < 40 || ri.height < 20) figures.push({ problem: 'size ' + Math.round(ri.width) + 'x' + Math.round(ri.height), text: snippet(fg) });
  });
  res.figures = figures;
  return res;
}

function setup(ifr, f) {
  var w = ifr.contentWindow, d = ifr.contentDocument;
  d.documentElement.style.scrollBehavior = 'auto';
  if (f.dark) { d.documentElement.classList.add('dark'); if (w.setThemeLabel) w.setThemeLabel(); }
  d.querySelectorAll('img[loading]').forEach(function (i) { i.loading = 'eager'; });
  if (f.tab && CFG.switchFn) w[CFG.switchFn](f.tab, false);
  var found = true;
  function locate() {
    var el = null;
    if (f.id) el = d.getElementById(f.id);
    else if (f.text) {
      var c = d.body.querySelectorAll('p,li,td,th,h1,h2,h3,h4,figcaption,summary');
      for (var i = 0; i < c.length; i++) {
        if (c[i].getBoundingClientRect().width > 0 && c[i].textContent.trim().indexOf(f.text) === 0) { el = c[i]; break; }
      }
    }
    if (el) w.scrollTo(0, el.getBoundingClientRect().top + w.scrollY - 150);
    else if (f.id || f.text) found = false;
  }
  var ready = d.fonts && d.fonts.ready ? d.fonts.ready : Promise.resolve();
  ready.then(function () {
    /* the web fonts and the pictures move the target as they arrive */
    locate(); setTimeout(locate, 700); setTimeout(locate, 1800);
    setTimeout(function () {
      results.push(CFG.audit ? audit(w, d, f) : { found: found });
      finish();
    }, 2600);
  });
}

CFG.frames.forEach(function (f) {
  var ifr = document.createElement('iframe');
  ifr.width = f.w; ifr.height = f.h;
  ifr.onload = function () { try { setup(ifr, f); } catch (e) { results.push({ error: String(e), tab: f.tab || '', w: f.w }); finish(); } };
  ifr.src = CFG.page;
  document.getElementById('row').appendChild(ifr);
});
</script></body></html>
"""


def find_chrome():
    candidates = [os.environ.get("CHROME", "")]
    for base in (os.environ.get("PROGRAMFILES", ""), os.environ.get("PROGRAMFILES(X86)", ""),
                 os.environ.get("LOCALAPPDATA", "")):
        if base:
            candidates.append(str(Path(base) / "Google" / "Chrome" / "Application" / "chrome.exe"))
    candidates += ["/usr/bin/google-chrome", "/usr/bin/chromium",
                   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise SystemExit("check_page: Chrome not found; set CHROME to its path, or use --static")


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serves docs/, and the test page from memory so that nothing is written there."""

    harness = ""

    def do_GET(self):
        if self.path.split("?")[0] == HARNESS_PATH:
            body = Handler.harness.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()

    def log_message(self, *args):
        pass


class Browser:
    def __init__(self):
        self.chrome = find_chrome()
        self.server = http.server.ThreadingHTTPServer(
            ("127.0.0.1", 0), functools.partial(Handler, directory=str(DOCS)))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.profile = tempfile.mkdtemp(prefix="check_page_")
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}{HARNESS_PATH}"
        self.runs = 0

    def close(self):
        self.server.shutdown()
        shutil.rmtree(self.profile, ignore_errors=True)

    def run(self, page, frames, audit, window, screenshot=None):
        """Open the frames in one window; return what each reported."""
        cfg = {"page": page, "frames": frames, "audit": audit, "switchFn": PAGES[page]["switch"]}
        Handler.harness = HARNESS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False))
        self.runs += 1
        url = f"{self.url}?{self.runs}"
        common = [self.chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                  f"--user-data-dir={self.profile}", "--virtual-time-budget=9000",
                  f"--window-size={window[0]},{window[1]}"]
        dom = subprocess.run(common + ["--dump-dom", url], capture_output=True,
                             timeout=300).stdout.decode("utf-8", "replace")
        m = re.search(r"CHECKRESULT(.*?)CHECKEND", dom, re.S)
        if not m:
            raise SystemExit(f"check_page: Chrome returned no result for {page}")
        results = json.loads(unquote(m.group(1)))
        if screenshot:
            if screenshot.exists():
                screenshot.unlink()
            subprocess.run(common + [f"--screenshot={screenshot}", url], capture_output=True, timeout=300)
            if not screenshot.exists():
                raise SystemExit(f"check_page: Chrome wrote no {screenshot.name}")
        return results


def layout_check(browser, name, widths=WIDTHS):
    """Return (faults, notes) for one page at every width."""
    faults, notes = [], []
    tabs = PAGES[name]["tabs"] or [""]
    for width in widths:
        frames = [{"w": width, "h": 800, "tab": t} for t in tabs]
        for r in browser.run(name, frames, True, (max(width, 500), 800 * len(frames))):
            where = f"{width} px" + (f", tab «{r['tab']}»" if r.get("tab") else "")
            if "error" in r:
                faults.append(f"{where}: script error in the test page: {r['error']}")
                continue
            if r["docScrollW"] > r["clientW"] + 1:
                faults.append(f"{where}: the page scrolls sideways ({r['docScrollW']} px of content)")
            for x in r["wide"]:
                label = x["tag"] + (f"#{x['id']}" if x["id"] else "")
                faults.append(f"{where}: <{label}> runs from {x['left']} to {x['right']} px: «{x['text']}»")
            for x in r["suspects"]:
                label = x["tag"] + (f"#{x['id']}" if x["id"] else "") + (f" class «{x['cls']}»" if x["cls"] else "")
                notes.append(f"{where}: reaches {x['right']} px: <{label}>, {x['position']}, height {x['h']}, "
                             f"inside {x['inside']}: «{x['text']}»")
            for src in r["broken"]:
                faults.append(f"{where}: image did not load: {src}")
            for x in r["figures"]:
                faults.append(f"{where}: figure, {x['problem']}: «{x['text']}»")
            for x in r["scrolling"]:
                notes.append(f"{where}: table scrolls inside its frame ({x['scrollW']} in {x['clientW']} px): «{x['text']}»")
    return sorted(set(faults), key=faults.index), notes


def parse_shot(spec):
    parts = [p.strip() for p in spec.split(";") if p.strip()]
    if not parts or parts[0] not in PAGES:
        raise SystemExit(f"check_page: --shot must start with one of {sorted(PAGES)}: {spec!r}")
    shot = {"page": parts[0], "w": 1280}
    for p in parts[1:]:
        if p == "dark":
            shot["dark"] = True
        elif "=" in p:
            key, value = p.split("=", 1)
            key = key.strip()
            if key not in ("tab", "id", "text", "w", "h"):
                raise SystemExit(f"check_page: unknown field {key!r} in --shot {spec!r}")
            shot[key] = int(value) if key in ("w", "h") else value.strip()
        else:
            raise SystemExit(f"check_page: cannot read {p!r} in --shot {spec!r}")
    shot.setdefault("h", 900 if shot["w"] >= 500 else 844)
    if shot.get("tab") and shot["tab"] not in PAGES[shot["page"]]["tabs"]:
        raise SystemExit(f"check_page: {shot['page']} has no tab {shot['tab']!r}")
    return shot


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Static and layout checks of the pages in docs/.")
    ap.add_argument("pages", nargs="*", help="pages to check (default: all)")
    ap.add_argument("--static", action="store_true", help="static checks only, without Chrome")
    ap.add_argument("--shot", action="append", default=[], metavar="SPEC",
                    help='a picture of one place: "essay.html; tab=timeline; text=1948; w=390; dark"')
    ap.add_argument("--out", help="folder for the pictures")
    ap.add_argument("--widths", help="widths to measure instead of %s, as 360,375" % ",".join(map(str, WIDTHS)))
    args = ap.parse_args()
    for p in args.pages:
        if p not in PAGES:
            raise SystemExit(f"check_page: unknown page {p!r}; known: {sorted(PAGES)}")
    shots = [parse_shot(s) for s in args.shot]
    try:
        widths = tuple(int(w) for w in args.widths.split(",")) if args.widths else WIDTHS
    except ValueError:
        raise SystemExit(f"check_page: --widths takes numbers separated by commas: {args.widths!r}")

    browser = None
    total = 0
    try:
        if shots:
            out = Path(args.out) if args.out else Path(tempfile.gettempdir()) / "wittgenstein_check"
            out.mkdir(parents=True, exist_ok=True)
            browser = Browser()
            for n, shot in enumerate(shots, 1):
                frame = {k: v for k, v in shot.items() if k != "page"}
                png = out / f"shot_{n}.png"
                res = browser.run(shot["page"], [frame], False, (max(shot["w"], 500), shot["h"]), png)
                lost = "" if res[0].get("found", True) else "  (the place was not found: top of the page)"
                print(f"{png}{lost}")
            if not args.pages:
                return 0
        for name in args.pages or sorted(PAGES):
            faults = static_check(name)
            notes = []
            if not args.static:
                browser = browser or Browser()
                more, notes = layout_check(browser, name, widths)
                faults += more
            total += len(faults)
            print(f"{name}: {'no fault found' if not faults else str(len(faults)) + ' fault(s)'}")
            for f in faults:
                print(f"  FAULT  {f}")
            for n in notes:
                print(f"  note   {n}")
    finally:
        if browser:
            browser.close()
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
