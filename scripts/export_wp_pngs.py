#!/usr/bin/env python3
"""Render all B1 Editorial Rule Plate inline SVGs referenced by _posts/*.md to 2x Retina PNGs.

WordPress.com Simple sanitizes inline <svg>, so this script produces tightly cropped,
blog-faithful B1 PNGs (warm archival paper, Newsreader title, top/bottom editorial rules)
under assets/images/opt/wp-png/<name>.png for zero-drift cross-posting.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import os
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = REPO_ROOT / "_posts"
SITE_DIR = REPO_ROOT / "_site"
SVG_DIR = REPO_ROOT / "assets" / "images" / "opt"
OUT_DIR = SVG_DIR / "wp-png"

# Bespoke .ed-card editorial HTML plates in _site/OpenSourceInTheEraOfAI/index.html
# keyed by stable PNG stem -> unique CSS class marker inside .ed-card
ED_HTML_PLATES: list[tuple[str, str, str]] = [
    ("oss-ed-timeline", "ed-tl-ledger", "Dual-track 2015 to 2026 timeline comparing shipping code and hardware traces against mentoring, reviewing, and governance"),
    ("oss-ed-workbench-2015-2016", "ed-workbench-grid", "Three 2015 to 2016 Ubuntu Unity archival artifacts: Google Melange GSoC acceptance, Inria Jenkins CI build configuration, and GCI mentor pull request review"),
    ("oss-ed-archives-2016-2019", "ed-contact-stack", "Six archival frames from 2016 to 2019 across New Delhi, LinuxCon Toronto with Linus Torvalds, IRD Paris, Red Hat Summit Boston, Google Mentor Summit, and PyCon US Cleveland"),
    ("oss-ed-telemetry-kpi", "ed-kpi-grid", "Verified 2026 telemetry KPIs under Throughput Asymmetry across GitHub PRs, slop share, review delays, and formal AI policies"),
    ("oss-ed-policy-shifts-2026", "ed-resp-grid", "Six open-source projects shifting from default-open queues to explicit trust gates in 2026 alongside curl maintainer Daniel Stenberg's quote"),
    ("oss-ed-gsoc-cliff-2015-2026", "ed-gsoc-grid", "Google Summer of Code 2015 to 2026 bar chart showing proposals rising 2.6x while volunteer mentor floors stayed flat or fell"),
    ("oss-ed-new-currency", "ed-currency-table", "Comparison table contrasting 2015 friction-gated open source with 2026 verification-gated open source across proof of work, bottlenecks, trust, audience, and openness"),
    ("oss-ed-three-legal-tiers", "ed-tier-grid", "Three legal tiers behind Open AI comparing custom-licensed weights, OSI-licensed weights, and full OSAID open-source AI"),
    ("oss-ed-representation-2018", "ed-plate-asym", "February 2018 Open Source 101 keynote photo and live audience reaction to GitHub's 2017 open-source representation survey"),
    ("oss-ed-three-blind-spots", "ed-trio-grid", "Three blind spots where naive AI bans backfire: English fluency bias, false-positive detectors, and hidden agent usage"),
    ("oss-ed-repro-funnel", "ed-funnel-grid", "Three-tier repro-first contribution funnel separating documentation, scoped bug fixes, and architectural changes by automated verification gates"),
    ("oss-ed-governance-matrix", "ed-matrix-frame", "2x2 Maintainer Governance Matrix matching contribution gates to maintainer bandwidth and primary repository objective"),
    ("oss-ed-three-branch-playbook", "ed-playbook-grid", "Three-branch merge-conflict playbook aligning contributors, maintainers, and enterprise AI leaders around proof of verification"),
]


def find_chrome() -> str:
    env_bin = os.environ.get("CHROME_BIN")
    if env_bin and Path(env_bin).exists():
        return env_bin
    for candidate in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        shutil.which("google-chrome"),
        shutil.which("google-chrome-stable"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ):
        if candidate and Path(candidate).exists():
            return str(candidate)
    raise RuntimeError(
        "Headless Chrome/Chromium not found. Set CHROME_BIN or install google-chrome/chromium."
    )

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,500;0,600;1,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
:root {
  --bg-canvas: #FAF8F5;
  --bg-subtle: #F2EFE9;
  --ink-primary: #141413;
  --ink-secondary: #373530;
  --ink-muted: #5F5B53;
  --rule-light: #E4DFD5;
  --rule-strong: #CCC5B8;
  --accent: #9A1B38;
  --accent-wash: #F7ECEF;
  --verified: #1B4D44;
  --verified-wash: #EAF2F0;
  --brass: #8F5706;
  --brass-bright: #D99B26;
  --brass-wash: #FBF4E4;
  --font-serif: "Newsreader", Georgia, serif;
  --font-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  --zfig-bar-before: #757067;
  --zfig-bar-teal: #1B4D44;
  --zfig-bar-cobalt: #1E4E8C;
  --zfig-bar-brass: #B07314;
  --zfig-bar-carmine: #9A1B38;
  --zfig-dark-box: #171715;
  --zfig-dark-border: #171715;
  --zfig-dark-text: #FAF8F5;
  --zfig-dark-sub: rgba(250, 248, 245, 0.78);
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--bg-canvas);
  color: var(--ink-secondary);
  font-family: var(--font-sans);
}
.wrap {
  width: 798px;
  padding: 20px 24px 18px;
  background: var(--bg-canvas);
}
.plate {
  width: 750px;
  border-top: 2px solid var(--ink-primary);
  border-bottom: 1px solid var(--rule-strong);
  padding: 15px 0 18px;
}
.plate-head {
  margin-bottom: 18px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--rule-light);
}
.plate-title {
  font-family: var(--font-serif);
  font-size: 21px;
  font-weight: 500;
  line-height: 1.24;
  color: var(--ink-primary);
  margin: 0;
}
.plate-title sup {
  font-size: 0.66em;
  vertical-align: super;
  line-height: 0;
}
.plate-sub {
  font-size: 13.5px;
  line-height: 1.48;
  color: var(--ink-muted);
  margin: 4px 0 0;
}
svg { display: block; width: 750px; height: auto; overflow: visible; }
svg .zfig-bg { fill: transparent; }
svg .zfig-mask { fill: var(--bg-canvas); }
svg .zfig-serif { font-family: var(--font-serif); fill: var(--ink-primary); }
svg .zfig-sans { font-family: var(--font-sans); fill: var(--ink-primary); }
svg .zfig-sans-sec { font-family: var(--font-sans); fill: var(--ink-secondary); }
svg .zfig-sans-muted { font-family: var(--font-sans); fill: var(--ink-muted); }
svg .zfig-mono { font-family: var(--font-mono); fill: var(--ink-primary); }
svg .zfig-mono-sec { font-family: var(--font-mono); fill: var(--ink-secondary); }
svg .zfig-mono-muted { font-family: var(--font-mono); fill: var(--ink-muted); }
svg .zfig-ink-teal { fill: var(--verified); }
svg .zfig-ink-brass { fill: var(--brass); }
svg .zfig-ink-carmine { fill: var(--accent); }
svg .zfig-ink-slate { fill: var(--ink-muted); }
svg .zfig-rule { stroke: var(--rule-light); stroke-width: 1; }
svg .zfig-rule-mid { stroke: var(--rule-strong); stroke-width: 1; }
svg .zfig-rule-strong { stroke: var(--ink-primary); stroke-width: 1.25; }
svg .zfig-rule-teal { stroke: var(--verified); stroke-width: 2; }
svg .zfig-rule-brass { stroke: var(--brass-bright); stroke-width: 2; }
svg .zfig-rule-carmine { stroke: var(--accent); stroke-width: 2; }
svg .zfig-rule-ink { stroke: var(--ink-primary); stroke-width: 2; }
svg .zfig-arrow { stroke: var(--ink-primary); stroke-width: 1.3; fill: none; stroke-linecap: square; }
svg .zfig-head { fill: var(--ink-primary); }
svg .zfig-arrow-muted { stroke: var(--ink-muted); stroke-width: 1.15; fill: none; }
svg .zfig-head-muted { fill: var(--ink-muted); }
svg .zfig-dash { stroke: var(--ink-muted); stroke-width: 1.15; stroke-dasharray: 4 3; fill: none; }
svg .zfig-gap-arrow { stroke: var(--accent); stroke-width: 1.35; fill: none; }
svg .zfig-gap-head { fill: var(--accent); }
svg .zfig-teal-arrow { stroke: var(--verified); stroke-width: 1.35; fill: none; }
svg .zfig-teal-head { fill: var(--verified); }
svg .zfig-node-paper { fill: var(--bg-canvas); stroke: var(--ink-primary); stroke-width: 1.15; }
svg .zfig-node-subtle { fill: var(--bg-subtle); stroke: var(--rule-strong); stroke-width: 1; }
svg .zfig-wash-subtle { fill: var(--bg-subtle); }
svg .zfig-wash-teal { fill: var(--verified-wash); }
svg .zfig-wash-carmine { fill: var(--accent-wash); }
svg .zfig-wash-brass { fill: var(--brass-wash); }
svg .zfig-bar-before { fill: var(--zfig-bar-before); }
svg .zfig-bar-teal { fill: var(--zfig-bar-teal); }
svg .zfig-bar-cobalt { fill: var(--zfig-bar-cobalt); }
svg .zfig-bar-brass { fill: var(--zfig-bar-brass); }
svg .zfig-bar-carmine { fill: var(--zfig-bar-carmine); }
svg .zfig-dark-box { fill: var(--zfig-dark-box); stroke: var(--zfig-dark-border); stroke-width: 1; }
svg .zfig-dark-txt { font-family: var(--font-sans); fill: var(--zfig-dark-text); }
svg .zfig-dark-sub { font-family: var(--font-sans); fill: var(--zfig-dark-sub); }
svg .zfig-dark-mono { font-family: var(--font-mono); fill: var(--zfig-dark-text); }
svg .zfig-dot-teal { fill: var(--verified); }
svg .zfig-dot-carmine { fill: var(--accent); }
svg .zfig-dot-brass { fill: var(--zfig-bar-brass); }
svg .zfig-dot-slate { fill: var(--zfig-bar-before); }
"""


def collect_plates() -> list[tuple[str, str, str]]:
    """Return unique (svg_file, title_html, subtitle_html) tuples from _posts/*.md."""
    seen: dict[str, tuple[str, str]] = {}
    for p in sorted(POSTS_DIR.glob("*.md")):
        txt = p.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"\{%\s*include\s+figure-svg\.html\s+(.*?)\s*%\}", txt, re.S):
            attrs = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
            fname = attrs.get("file", "").strip()
            if fname and fname not in seen:
                seen[fname] = (attrs.get("title", "").strip(), attrs.get("subtitle", "").strip())
    return [(k, v[0], v[1]) for k, v in seen.items()]


def parse_svg_height(svg_text: str) -> int:
    m = re.search(r'viewBox="0\s+0\s+750\s+(\d+(?:\.\d+)?)"', svg_text)
    if m:
        return int(round(float(m.group(1))))
    m2 = re.search(r'height="(\d+(?:\.\d+)?)"', svg_text)
    return int(round(float(m2.group(1)))) if m2 else 320


def render_plate(fname: str, title: str, subtitle: str, tmpdir: Path, chrome_bin: str) -> Path:
    svg_path = SVG_DIR / fname
    svg_text = svg_path.read_text(encoding="utf-8")
    svg_h = parse_svg_height(svg_text)

    # Estimate exact rendered height: wrap padding (38) + plate padding (35) + head (56 + sub) + svg_h
    head_h = 56 if title else 0
    if title and len(re.sub(r"<[^>]+>", "", title)) > 64:
        head_h += 26
    if subtitle:
        head_h += 24
    win_h = 38 + 36 + head_h + svg_h + 6

    head_html = ""
    if title:
        sub_html = f'<p class="plate-sub">{subtitle}</p>' if subtitle else ""
        head_html = f'<div class="plate-head"><div class="plate-title">{title}</div>{sub_html}</div>'

    doc = (
        f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
        f'<body><div class="wrap"><div class="plate">{head_html}{svg_text}</div></div></body></html>'
    )
    html_file = tmpdir / f"{Path(fname).stem}.html"
    png_file = OUT_DIR / f"{Path(fname).stem}.png"
    html_file.write_text(doc, encoding="utf-8")

    cmd = [
        chrome_bin,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        f"--window-size=798,{win_h}",
        "--virtual-time-budget=4000",
        f"--screenshot={png_file}",
    ]
    if sys.platform.startswith("linux"):
        cmd.extend(["--no-sandbox", "--disable-dev-shm-usage"])
    cmd.append(f"file://{html_file}")

    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return png_file


def render_ed_html_plates(chrome_bin: str, only_missing: bool = False) -> int:
    """Screenshot bespoke .ed-card HTML plates from built _site/OpenSourceInTheEraOfAI/index.html at 2x Retina."""
    built_html = SITE_DIR / "OpenSourceInTheEraOfAI" / "index.html"
    if not built_html.exists():
        print(f"Skipping .ed-card HTML plates ({built_html} not built yet; run `bundle exec jekyll build` first).")
        return 0

    src = built_html.read_text(encoding="utf-8")
    figures = list(re.finditer(r'<figure class="ed-figure">(.*?)</figure>', src, re.S))
    cards_by_marker: dict[str, str] = {}
    for m in figures:
        frag = m.group(1)
        if 'class="ed-card"' not in frag:
            continue
        # Extract the <div class="ed-card">...</div> up to <figcaption>
        card_html = re.sub(r"<figcaption\b.*?</figcaption>", "", frag, flags=re.S | re.I).strip()
        card_html = re.sub(r'\s+loading="lazy"', ' loading="eager"', card_html)
        for stem, marker, _ in ED_HTML_PLATES:
            if marker in card_html and stem not in cards_by_marker:
                cards_by_marker[stem] = card_html

    pending: list[tuple[str, str]] = []
    post_mtime = (POSTS_DIR / "2026-12-01-OpenSourceInTheEraOfAI.md").stat().st_mtime
    for stem, _, _ in ED_HTML_PLATES:
        if stem not in cards_by_marker:
            continue
        png_path = OUT_DIR / f"{stem}.png"
        if only_missing and png_path.exists() and png_path.stat().st_mtime >= post_mtime:
            continue
        pending.append((stem, cards_by_marker[stem]))

    if not pending:
        print(f"All {len(ED_HTML_PLATES)} editorial .ed-card PNG plates in {OUT_DIR} are already up to date.")
        return 0

    # Serve _site/ + a temp overlay dir via local HTTP server so /assets/... resolves identically to production
    shot_dir = SITE_DIR / "_wp_plate_shots"
    shot_dir.mkdir(exist_ok=True)

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:
            pass

    handler = functools.partial(QuietHandler, directory=str(SITE_DIR))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    override_css = """
    @import url('https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400..500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
    html, body { margin: 0; padding: 0; background: #FAF8F5 !important; }
    .wp-shot-wrap { width: 798px; padding: 18px 24px 18px; background: #FAF8F5; box-sizing: border-box; }
    .wp-shot-wrap .post-prose { width: 750px; max-width: 750px; margin: 0; padding: 0; }
    .wp-shot-wrap .ed-figure { margin: 0 !important; }
    .wp-shot-wrap .ed-plate-zoom, .wp-shot-wrap .ed-roadmap { display: none !important; }
    """

    rendered = 0
    try:
        for stem, card_html in pending:
            shot_html = shot_dir / f"{stem}.html"
            png_file = OUT_DIR / f"{stem}.png"
            doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<link rel="stylesheet" href="/assets/css/style.css">
<style>{override_css}</style>
</head><body>
<div class="wp-shot-wrap"><div class="post-prose"><figure class="ed-figure">{card_html}</figure></div></div>
<script>
(async () => {{
  try {{ await document.fonts.ready; }} catch (e) {{}}
  const imgs = Array.from(document.images);
  await Promise.all(imgs.map(im => im.complete ? Promise.resolve() : new Promise(r => {{ im.onload = r; im.onerror = r; }})));
  const h = Math.ceil(document.querySelector('.wp-shot-wrap').getBoundingClientRect().height);
  document.title = 'SHOT_H:' + h;
}})();
</script>
</body></html>"""
            shot_html.write_text(doc, encoding="utf-8")
            url = f"http://127.0.0.1:{port}/_wp_plate_shots/{stem}.html"

            base_flags = [chrome_bin, "--headless=new", "--disable-gpu", "--hide-scrollbars"]
            if sys.platform.startswith("linux"):
                base_flags.extend(["--no-sandbox", "--disable-dev-shm-usage"])

            dom_out = subprocess.check_output(
                base_flags + ["--window-size=798,2400", "--virtual-time-budget=5000", "--dump-dom", url],
                text=True,
                stderr=subprocess.DEVNULL,
            )
            hm = re.search(r"SHOT_H:(\d+)", dom_out)
            win_h = int(hm.group(1)) + 2 if hm else 640

            subprocess.run(
                base_flags
                + [
                    "--force-device-scale-factor=2",
                    f"--window-size=798,{win_h}",
                    "--virtual-time-budget=5000",
                    f"--screenshot={png_file}",
                    url,
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            kb = png_file.stat().st_size / 1024
            print(f"  {png_file.name:42} ({kb:5.1f} KB, 798x{win_h}@2x)")
            rendered += 1
    finally:
        httpd.shutdown()
        httpd.server_close()
        shutil.rmtree(shot_dir, ignore_errors=True)

    print(f"Exported {rendered} editorial .ed-card PNG plates to {OUT_DIR}")
    return rendered


def main() -> None:
    parser = argparse.ArgumentParser(description="Export B1 inline SVGs and editorial plates to 2x Retina PNGs.")
    parser.add_argument(
        "--only-missing",
        action="store_true",
        help="Only render plates that do not yet have a PNG (or whose source is newer than the PNG).",
    )
    parser.add_argument(
        "--ed-plates-only",
        action="store_true",
        help="Only render bespoke .ed-card HTML plates from _site/OpenSourceInTheEraOfAI/index.html.",
    )
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    chrome_bin: str | None = None

    if not args.ed_plates_only:
        plates = collect_plates()
        to_render: list[tuple[str, str, str]] = []
        for fname, title, subtitle in plates:
            svg_path = SVG_DIR / fname
            png_path = OUT_DIR / f"{Path(fname).stem}.png"
            if not svg_path.exists():
                continue
            if args.only_missing and png_path.exists() and png_path.stat().st_mtime >= svg_path.stat().st_mtime:
                continue
            to_render.append((fname, title, subtitle))

        if to_render:
            chrome_bin = find_chrome()
            with tempfile.TemporaryDirectory() as td:
                tmp = Path(td)
                for fname, title, subtitle in to_render:
                    out = render_plate(fname, title, subtitle, tmp, chrome_bin)
                    kb = out.stat().st_size / 1024
                    print(f"  {out.name:42} ({kb:5.1f} KB)")
            print(f"Exported {len(to_render)} B1 SVG PNG plates to {OUT_DIR}")
        else:
            print(f"All {len(plates)} B1 SVG PNG plates in {OUT_DIR} are already up to date.")

    if chrome_bin is None:
        chrome_bin = find_chrome()
    render_ed_html_plates(chrome_bin, only_missing=args.only_missing)


if __name__ == "__main__":
    main()
