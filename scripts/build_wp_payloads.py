#!/usr/bin/env python3
"""Convert synced GFM blog posts (_includes/post-md/*.md) into WordPress Gutenberg block payloads.

Modes:
- `summary` (DEFAULT — canonical-safe for WordPress.com): emits a concise ~160-280 word
  executive brief (attribution banner, hero figure linked to canonical URL, summary + lead
  thesis quote, scannable "Inside the Full Essay" outline, core CTA button, and repo/demo links)
  so jigyasagrover.wordpress.com drives referral traffic without duplicating full text under
  WordPress.com's self-referencing `<link rel="canonical">`.
- `full` (opt-in via `--mode full`): converts the entire GFM twin into registered core Gutenberg
  blocks (striped auto-width tables, uncropped core/gallery grids, 2x Retina PNG figures,
  native figcaptions, and canonical https://jigyasa-grover.github.io/... links).
"""

from __future__ import annotations

import argparse
import html
import json
import re
import struct
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = REPO_ROOT / "_posts"
TWIN_DIR = REPO_ROOT / "_includes" / "post-md"
WP_PNG_DIR = REPO_ROOT / "assets" / "images" / "opt" / "wp-png"
WP_SYNC_MAP_FILE = REPO_ROOT / "_data" / "wp_sync_map.yml"
POSTS_META_FILE = REPO_ROOT / "_data" / "posts_meta.yml"
SITE_URL = "https://jigyasa-grover.github.io"

# Legacy WordPress URL -> canonical GitHub Pages URL fallback map
WP_LEGACY_URL_MAP = {
    "research-reading-approaches-to-click-through-rate-estimation-1-x": f"{SITE_URL}/research-reading-approaches-to-click-through-rate-estimation-1-x/",
    "research-reading-approaches-to-click-through-rate-estimation-2-x": f"{SITE_URL}/research-reading-approaches-to-click-through-rate-estimation-2-x/",
    "research-reading-approaches-to-click-through-rate-estimation-3-x": f"{SITE_URL}/research-reading-approaches-to-click-through-rate-estimation-3-x/",
    "perceiving-python-programming-paradigms": f"{SITE_URL}/perceiving-python-programming-paradigms/",
}

# Editorial HTML plates exported at 2x Retina to assets/images/opt/wp-png/<stem>.png.
# Matches each plate's serialized Markdown twin header -> (png_stem, alt_text)
ED_HTML_PLATE_PNGS: list[tuple[str, str, str]] = [
    ("Building Code vs. Stewarding Communities", "oss-ed-timeline", "Dual-track 2015 to 2026 timeline comparing shipping code and hardware traces against mentoring, reviewing, and governance"),
    ("When Mechanical Friction Acted as Open Source", "oss-ed-workbench-2015-2016", "Three 2015 to 2016 Ubuntu Unity archival artifacts: Google Melange GSoC acceptance, Inria Jenkins CI build configuration, and GCI mentor pull request review"),
    ("How Legible Commits Compounded Into Research", "oss-ed-archives-2016-2019", "Six archival frames from 2016 to 2019 across New Delhi, LinuxCon Toronto with Linus Torvalds, IRD Paris, Red Hat Summit Boston, Google Mentor Summit, and PyCon US Cleveland"),
    ("Open Source Under Throughput Asymmetry", "oss-ed-telemetry-kpi", "Verified 2026 telemetry KPIs under Throughput Asymmetry across GitHub PRs, slop share, review delays, and formal AI policies"),
    ("Six Projects, One Direction", "oss-ed-policy-shifts-2026", "Six open-source projects shifting from default-open queues to explicit trust gates in 2026 alongside curl maintainer Daniel Stenberg's quote"),
    ("The New Currency of Open Source", "oss-ed-new-currency", "Comparison table contrasting 2015 friction-gated open source with 2026 verification-gated open source across proof of work, bottlenecks, trust, audience, and openness"),
    ("Three Legal Tiers Behind", "oss-ed-three-legal-tiers", "Three legal tiers behind Open AI comparing custom-licensed weights, OSI-licensed weights, and full OSAID open-source AI"),
    ("Why Contribution Gates Must Filter Bots", "oss-ed-representation-2018", "February 2018 Open Source 101 keynote photo and live audience reaction to GitHub's 2017 open-source representation survey"),
    ("Where Naive AI Bans Backfire", "oss-ed-three-blind-spots", "Three blind spots where naive AI bans backfire: English fluency bias, false-positive detectors, and hidden agent usage"),
    ("The 3-Tier Repro-First Contribution Funnel", "oss-ed-repro-funnel", "Three-tier repro-first contribution funnel separating documentation, scoped bug fixes, and architectural changes by automated verification gates"),
    ("2×2 Maintainer Governance Matrix", "oss-ed-governance-matrix", "2x2 Maintainer Governance Matrix matching contribution gates to maintainer bandwidth and primary repository objective"),
    ("How to Resolve the Conflict Today", "oss-ed-three-branch-playbook", "Three-branch merge-conflict playbook aligning contributors, maintainers, and enterprise AI leaders around proof of verification"),
]


def swap_ed_plates_to_pngs(md: str) -> str:
    """Replace serialized .ed-card text/gallery blocks with crisp 2x Retina PNG plates when exported."""
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i]
        matched = None
        if ln.startswith("**"):
            for needle, stem, alt in ED_HTML_PLATE_PNGS:
                if needle in ln and (WP_PNG_DIR / f"{stem}.png").exists():
                    matched = (stem, alt)
                    break
        if matched is not None:
            stem, alt = matched
            # Find closing single-line *caption* terminating this editorial figure
            cap_idx = None
            for k in range(i + 1, min(n, i + 70)):
                s = lines[k].strip()
                if s.startswith("*") and s.endswith("*") and not s.startswith("**") and len(s) > 15:
                    cap_idx = k
                    break
            if cap_idx is not None:
                out.append(f"![{alt}]({SITE_URL}/assets/images/opt/wp-png/{stem}.png)")
                out.append("")
                out.append(lines[cap_idx])
                i = cap_idx + 1
                continue
        out.append(ln)
        i += 1
    return "\n".join(out)


def load_wp_sync_config() -> dict[str, Any]:
    """Parse _data/wp_sync_map.yml using pure Python stdlib (zero third-party deps)."""
    cfg: dict[str, Any] = {
        "site_id": "85353613",
        "site_url": "https://jigyasagrover.wordpress.com",
        "canonical_site_url": SITE_URL,
        "posts": [],
    }
    if not WP_SYNC_MAP_FILE.exists():
        return cfg

    current: dict[str, Any] | None = None
    for raw_line in WP_SYNC_MAP_FILE.read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if not raw_line.startswith(" "):
            m = re.match(r"^([a-zA-Z0-9_]+):\s*(.*)$", line)
            if m and m.group(1) != "posts":
                cfg[m.group(1)] = m.group(2).strip().strip('"\'')
            continue
        m_item = re.match(r"^\s*-\s+([a-zA-Z0-9_]+):\s*(.*)$", line)
        if m_item:
            if current:
                cfg["posts"].append(current)
            current = {m_item.group(1): _parse_scalar(m_item.group(2))}
            continue
        m_kv = re.match(r"^\s+([a-zA-Z0-9_]+):\s*(.*)$", line)
        if m_kv and current is not None:
            current[m_kv.group(1)] = _parse_scalar(m_kv.group(2))
    if current:
        cfg["posts"].append(current)
    return cfg


def _parse_scalar(val: str) -> Any:
    v = val.strip().strip('"\'')
    if v.lower() == "true":
        return True
    if v.lower() == "false":
        return False
    if v.lower() in ("null", "none", "~", ""):
        return None
    if re.fullmatch(r"\d+", v):
        return int(v)
    return v


WP_SYNC_MAP: list[dict[str, Any]] = load_wp_sync_config()["posts"]


def find_post_file(slug: str) -> Path:
    matches = sorted(POSTS_DIR.glob(f"*-{slug}.md"))
    if not matches:
        raise FileNotFoundError(f"No post file found in _posts/ for slug {slug}")
    return matches[0]


def read_post_frontmatter(post_path: Path) -> dict[str, str]:
    txt = post_path.read_text(encoding="utf-8")
    fm = txt.split("---", 2)[1] if txt.startswith("---") else ""
    out: dict[str, str] = {}
    for key in ("title", "date", "last_modified_at", "archival", "noindex"):
        m = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
        if m:
            raw = m.group(1).strip()
            if (raw.startswith('"') and raw.endswith('"')) or (raw.startswith("'") and raw.endswith("'")):
                raw = raw[1:-1]
            out[key] = raw.strip()
    if "title" not in out:
        out["title"] = post_path.stem
    if "date" not in out:
        dm = re.match(r"^(\d{4}-\d{2}-\d{2})-", post_path.name)
        if dm:
            out["date"] = f"{dm.group(1)}T12:00:00"
    elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", out["date"]):
        out["date"] = f"{out['date']}T12:00:00"
    return out


def read_post_title(post_path: Path) -> str:
    return read_post_frontmatter(post_path)["title"]


def rewrite_url(url: str, slug: str) -> str:
    u = url.strip()
    if u.startswith("#"):
        return f"{SITE_URL}/{slug}/{u}"
    if u.startswith("/") and not u.startswith("//"):
        return f"{SITE_URL}{u}"
    if "jigyasagrover.wordpress.com" in u:
        for key, target in WP_LEGACY_URL_MAP.items():
            if key in u:
                return target
        return f"{SITE_URL}/blog/"
    # Swap inline B1 SVG URLs to 2x PNG equivalents if exported
    svg_m = re.match(rf"^{re.escape(SITE_URL)}/assets/images/opt/([A-Za-z0-9._-]+)\.svg$", u)
    if svg_m:
        stem = svg_m.group(1)
        if (WP_PNG_DIR / f"{stem}.png").exists():
            return f"{SITE_URL}/assets/images/opt/wp-png/{stem}.png"
    return u


def render_inline(md_text: str, slug: str) -> str:
    """Convert inline GFM (code, links, bold, italic, sup) to clean WordPress HTML."""
    code_slots: list[str] = []

    def _stash_code(m: re.Match[str]) -> str:
        code_slots.append(f"<code>{html.escape(m.group(1), quote=False)}</code>")
        return f"\x00CODE{len(code_slots) - 1}\x00"

    s = re.sub(r"`([^`]+)`", _stash_code, md_text)

    # Stash inline images (rare, e.g., inside list items)
    img_slots: list[str] = []

    def _stash_img(m: re.Match[str]) -> str:
        alt = html.escape(m.group(1).strip(), quote=True)
        src = html.escape(rewrite_url(m.group(2).strip(), slug), quote=True)
        img_slots.append(f'<img src="{src}" alt="{alt}"/>')
        return f"\x00IMG{len(img_slots) - 1}\x00"

    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", _stash_img, s)

    # Stash links (handles nested bold/code inside link label)
    link_slots: list[str] = []

    def _stash_link(m: re.Match[str]) -> str:
        label = render_inline_no_links(m.group(1), code_slots)
        href = html.escape(rewrite_url(m.group(2), slug), quote=True)
        link_slots.append(f'<a href="{href}">{label}</a>')
        return f"\x00LINK{len(link_slots) - 1}\x00"

    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _stash_link, s)
    s = render_inline_no_links(s, code_slots)

    for idx, anchor in enumerate(link_slots):
        s = s.replace(f"\x00LINK{idx}\x00", anchor)
    for idx, im_html in enumerate(img_slots):
        s = s.replace(f"\x00IMG{idx}\x00", im_html)
    for idx, code_html in enumerate(code_slots):
        s = s.replace(f"\x00CODE{idx}\x00", code_html)
    return s


def render_inline_no_links(text: str, code_slots: list[str]) -> str:
    # Unescape standard Markdown backslash escapes before HTML-escaping
    s = re.sub(r"\\([*_`\[\]()#+\-.!])", r"\1", text)
    s = html.escape(s, quote=False)
    # Bold + Italic
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", s)
    # Bold
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    # Italic (*...* avoiding mid-word underscores)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    # Restore code slots if called inside link labels
    for idx, code_html in enumerate(code_slots):
        s = s.replace(f"\x00CODE{idx}\x00", code_html)
    return s


def wp_paragraph(inner_html: str, font_size: str = "") -> str:
    if font_size:
        return (
            f'<!-- wp:paragraph {{"fontSize":"{font_size}"}} -->\n'
            f'<p class="has-{font_size}-font-size">{inner_html}</p>\n'
            "<!-- /wp:paragraph -->"
        )
    return f"<!-- wp:paragraph -->\n<p>{inner_html}</p>\n<!-- /wp:paragraph -->"


def wp_spacer(height_px: int = 18) -> str:
    return (
        f'<!-- wp:spacer {{"height":"{height_px}px"}} -->\n'
        f'<div style="height:{height_px}px" aria-hidden="true" class="wp-block-spacer"></div>\n'
        "<!-- /wp:spacer -->"
    )


def wp_youtube_embed(url: str) -> str:
    u = html.escape(url, quote=True)
    return (
        f'<!-- wp:embed {{"url":"{url}","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"}} -->\n'
        '<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio">'
        f'<div class="wp-block-embed__wrapper">\n{u}\n</div></figure>\n'
        "<!-- /wp:embed -->"
    )


def wp_video(url: str) -> str:
    u = html.escape(url, quote=True)
    return (
        '<!-- wp:video -->\n'
        f'<figure class="wp-block-video"><video controls src="{u}"></video></figure>\n'
        "<!-- /wp:video -->"
    )


def _local_image_aspect_ratio(url: str) -> float | None:
    """Return width/height for a repo-local image URL, or None if external/unreadable."""
    prefix = f"{SITE_URL}/"
    if not url.startswith(prefix):
        return None
    lp = REPO_ROOT / url[len(prefix):]
    if not lp.is_file():
        return None
    b = lp.read_bytes()
    if b[:8] == b"\x89PNG\r\n\x1a\n" and len(b) >= 24:
        w, h = struct.unpack(">II", b[16:24])
        return w / h if h else None
    if b[:6] in (b"GIF87a", b"GIF89a") and len(b) >= 10:
        w, h = struct.unpack("<HH", b[6:10])
        return w / h if h else None
    if b[:2] == b"\xff\xd8":
        i = 2
        while i < len(b) - 9:
            if b[i] != 0xFF:
                i += 1
                continue
            marker = b[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", b[i + 5 : i + 9])
                return w / h if h else None
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                i += 2
            else:
                ln = struct.unpack(">H", b[i + 2 : i + 4])[0]
                i += 2 + ln
    return None


def _is_external_badge_img(url: str) -> bool:
    low = url.lower()
    return ("colab-badge" in low or "shields.io" in low or low.endswith(".svg")) and not url.startswith(SITE_URL)


def wp_heading(level: int, inner_html: str) -> str:
    lvl = max(2, min(4, level))
    attr = "" if lvl == 2 else f' {{"level":{lvl}}}'
    return f'<!-- wp:heading{attr} -->\n<h{lvl} class="wp-block-heading">{inner_html}</h{lvl}>\n<!-- /wp:heading -->'


def wp_quote(paragraphs: list[str]) -> str:
    body = "\n".join(wp_paragraph(p) for p in paragraphs)
    return f'<!-- wp:quote -->\n<blockquote class="wp-block-quote">{body}</blockquote>\n<!-- /wp:quote -->'


def wp_code(code_text: str) -> str:
    escaped = html.escape(code_text, quote=False)
    return f'<!-- wp:code -->\n<pre class="wp-block-code"><code>{escaped}</code></pre>\n<!-- /wp:code -->'


def wp_separator() -> str:
    return '<!-- wp:separator -->\n<hr class="wp-block-separator has-alpha-channel-opacity"/>\n<!-- /wp:separator -->'


def wp_cta_button(label: str, url: str) -> str:
    lbl = html.escape(label, quote=False)
    href = html.escape(url, quote=True)
    return (
        "<!-- wp:buttons -->\n"
        '<div class="wp-block-buttons"><!-- wp:button -->\n'
        f'<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="{href}">{lbl}</a></div>\n'
        "<!-- /wp:button --></div>\n"
        "<!-- /wp:buttons -->"
    )


def load_post_meta(slug: str) -> dict[str, str]:
    """Read key string fields for /<slug>/ from _data/posts_meta.yml using pure stdlib."""
    out: dict[str, str] = {}
    if not POSTS_META_FILE.exists():
        return out
    target_hdr = f'"/{slug}/":'
    in_block = False
    wanted = ("summary", "og_image", "og_image_alt", "repo_url", "live_url", "skill_url", "category")
    for raw_line in POSTS_META_FILE.read_text(encoding="utf-8").splitlines():
        if not raw_line.startswith(" "):
            if raw_line.strip() == target_hdr:
                in_block = True
                continue
            if in_block and raw_line.strip():
                break
            continue
        if not in_block:
            continue
        m = re.match(r"^  ([a-z_]+):\s*(.+)$", raw_line)
        if m and m.group(1) in wanted:
            val = m.group(2).strip()
            if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                val = val[1:-1]
            out[m.group(1)] = val.replace('\\"', '"').strip()
    return out


def _heading_anchor(text: str) -> str:
    clean = re.sub(r"`([^`]+)`", r"\1", text)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = re.sub(r"[*_]", "", clean)
    slug = re.sub(r"[^\w\s-]", "", clean.lower()).strip()
    return re.sub(r"[\s_]+", "-", slug).strip("-")


def gfm_to_summary_gutenberg(md: str, slug: str) -> str:
    """Build a canonical-safe executive summary teaser linking readers to jigyasa-grover.github.io."""
    md = md.strip()
    md = re.sub(r"^\{%\s*raw\s*%\}\s*", "", md)
    md = re.sub(r"\s*\{%\s*endraw\s*%\}$", "", md)
    md = swap_ed_plates_to_pngs(md)
    lines = md.splitlines()

    canonical_url = f"{SITE_URL}/{slug}/"
    meta = load_post_meta(slug)

    # Extract lead thesis quote, opening narrative paragraphs, first visual, and H2 section titles
    first_quote: str = ""
    lead_paras: list[str] = []
    headings: list[str] = []
    first_img: tuple[str, str] | None = None  # (url, alt)

    in_code = False
    i = 0
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        if s.startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code or not s:
            i += 1
            continue

        hm = re.match(r"^##\s+(.*)$", s)
        if hm:
            htxt = re.sub(r"^\*\*([^*]+)\*\*$", r"\1", hm.group(1).strip())
            if not re.match(r"^(?:Continue Reading|References|Further Reading)", htxt, re.I):
                headings.append(htxt)
            i += 1
            continue

        im = _match_standalone_image(s)
        if im:
            alt, raw_url, _ = im
            if first_img is None and not _is_external_badge_img(raw_url):
                resolved = rewrite_url(raw_url, slug)
                if not resolved.lower().endswith(".svg"):
                    first_img = (resolved, alt or meta.get("og_image_alt") or slug)
            i += 1
            continue

        if s.startswith(">"):
            q_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                ql = re.sub(r"^>\s?", "", lines[i].strip())
                if ql:
                    q_lines.append(ql)
                i += 1
            q_text = " ".join(q_lines).strip()
            if not first_quote and q_text and not q_text.startswith("*Looking back") and not q_text.startswith("*Note from"):
                first_quote = q_text
            continue

        # Collect up to 2 concise opening paragraphs before the first major heading
        if (
            not headings
            and len(lead_paras) < 2
            and not re.match(r"^(?:#{1,6}\s+|[-*+]\s+|\d+\.\s+|\||-{3,}|\*{3,}|\[Watch )", s)
            and not (s.startswith("*") and s.endswith("*") and not s.startswith("**"))
        ):
            p_lines = [s]
            i += 1
            while i < n:
                cur = lines[i].strip()
                if not cur or re.match(r"^(?:```|#{1,6}\s+|>|[-*+]\s+|\d+\.\s+|\||-{3,}|\*{3,}|!\[|\[!\[)", cur):
                    break
                p_lines.append(cur)
                i += 1
            para = " ".join(p_lines).strip()
            if len(para.split()) >= 12:
                lead_paras.append(para)
            continue

        i += 1

    # Prefer curated og_image (if raster or mapped wp-png) over inline body image
    hero_img: tuple[str, str] | None = None
    og_img = meta.get("og_image", "")
    if og_img:
        og_resolved = rewrite_url(og_img, slug)
        if not og_resolved.lower().endswith(".svg"):
            hero_img = (og_resolved, meta.get("og_image_alt") or slug)
    if hero_img is None:
        hero_img = first_img

    blocks: list[str] = [
        wp_paragraph(
            f'<em>Canonical edition (full article, interactive figures, runnable code &amp; FAQs) lives at '
            f'<a href="{canonical_url}">jigyasa-grover.github.io/{slug}/</a>.</em>',
            font_size="small",
        ),
    ]

    if hero_img:
        blocks.append(wp_image(hero_img[0], hero_img[1], href=canonical_url))
        blocks.append(wp_spacer(18))

    if meta.get("summary"):
        blocks.append(wp_paragraph(f'<strong>Executive Summary:</strong> {render_inline(meta["summary"], slug)}'))

    if first_quote:
        blocks.append(wp_quote([render_inline(first_quote, slug)]))

    # Include at most ~160 words of opening context so WordPress never duplicates the body
    added_words = 0
    for p in lead_paras:
        p_words = len(p.split())
        if added_words > 0 and added_words + p_words > 180:
            break
        blocks.append(wp_paragraph(render_inline(p, slug)))
        added_words += p_words
        if added_words >= 120:
            break

    if headings:
        blocks.append(wp_heading(2, "Inside the Full Technical Deep Dive"))
        outline_items: list[str] = []
        for htxt in headings[:6]:
            anc = _heading_anchor(htxt)
            href = f"{canonical_url}#{anc}" if anc else canonical_url
            label = render_inline(htxt, slug)
            outline_items.append(f'<a href="{html.escape(href, quote=True)}">{label}</a>')
        blocks.append(wp_list(outline_items, ordered=False))

    blocks.append(wp_spacer(14))
    blocks.append(wp_cta_button("Read the Full Essay on jigyasa-grover.github.io →", canonical_url))

    extras: list[str] = []
    if meta.get("repo_url"):
        extras.append(f'<a href="{html.escape(meta["repo_url"], quote=True)}">GitHub Repository ↗</a>')
    if meta.get("live_url"):
        extras.append(f'<a href="{html.escape(meta["live_url"], quote=True)}">Interactive Demo ↗</a>')
    if meta.get("skill_url"):
        extras.append(f'<a href="{html.escape(meta["skill_url"], quote=True)}">Agent Skill (SKILL.md) ↗</a>')
    extras.append(f'<a href="{SITE_URL}/blog/">All Technical Essays →</a>')

    blocks.append(wp_separator())
    blocks.append(wp_paragraph(" · ".join(extras), font_size="small"))
    return "\n\n".join(blocks)


def wp_image(url: str, alt: str, caption_html: str = "", href: str = "") -> str:
    u = html.escape(url, quote=True)
    a = html.escape(alt, quote=True)
    img_tag = f'<img src="{u}" alt="{a}"/>'
    if href:
        h = html.escape(href, quote=True)
        img_tag = f'<a href="{h}">{img_tag}</a>'
    cap = ""
    if caption_html:
        c = caption_html.strip()
        # Italicize captions so Baskerville visually distinguishes them from upright body prose
        if not (c.startswith("<em>") and c.endswith("</em>")):
            c = f"<em>{c}</em>"
        cap = f'<figcaption class="wp-element-caption">{c}</figcaption>'
    return (
        '<!-- wp:image {"sizeSlug":"large"} -->\n'
        f'<figure class="wp-block-image size-large">{img_tag}{cap}</figure>\n'
        "<!-- /wp:image -->"
    )


def wp_gallery(
    items: list[tuple[str, str, str, str]],
    columns: int = 2,
    gallery_caption_html: str = "",
) -> str:
    """Emit a valid WordPress 6.x core/gallery with uncropped nested core/image blocks."""
    cols = max(2, min(3, columns))
    inner = "\n\n".join(wp_image(u, a, cap, href) for (u, a, cap, href) in items)
    gcap = (
        f'<figcaption class="blocks-gallery-caption wp-element-caption">{gallery_caption_html}</figcaption>'
        if gallery_caption_html
        else ""
    )
    return (
        f'<!-- wp:gallery {{"columns":{cols},"linkTo":"none","imageCrop":false}} -->\n'
        f'<figure class="wp-block-gallery has-nested-images columns-{cols}">{inner}{gcap}</figure>\n'
        "<!-- /wp:gallery -->"
    )


def wp_list(items: list[str], ordered: bool) -> str:
    tag = "ol" if ordered else "ul"
    attr = ' {"ordered":true}' if ordered else ""
    cls = "wp-block-list"
    inner = "\n".join(f"<!-- wp:list-item -->\n<li>{it}</li>\n<!-- /wp:list-item -->" for it in items)
    return f'<!-- wp:list{attr} -->\n<{tag} class="{cls}">{inner}</{tag}>\n<!-- /wp:list -->'


def wp_table(header: list[str], rows: list[list[str]]) -> str:
    ths = "".join(f"<th>{c}</th>" for c in header)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (
        '<!-- wp:table {"hasFixedLayout":false,"className":"is-style-stripes"} -->\n'
        f'<figure class="wp-block-table is-style-stripes"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></figure>\n'
        "<!-- /wp:table -->"
    )


def parse_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    cells = re.split(r"(?<!\\)\|", s)
    return [c.replace("\\|", "|").strip() for c in cells]


def _match_standalone_image(stripped: str) -> tuple[str, str, str] | None:
    """Return (alt, img_url, link_href) if line is a standalone image or linked image."""
    im_linked = re.match(r"^\[!\[([^\]]*)\]\(([^)\s]+)\)\]\(([^)\s]+)\)\s*$", stripped)
    if im_linked:
        return im_linked.group(1).strip(), im_linked.group(2).strip(), im_linked.group(3).strip()
    im_plain = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$", stripped)
    if im_plain:
        return im_plain.group(1).strip(), im_plain.group(2).strip(), ""
    return None


def _is_short_bold_plate_caption(line: str, next_non_empty: str) -> bool:
    """Detect concise photo-plate caption lines like '**Apr 2016 · New Delhi** WTM Delhi GSoC session'."""
    s = line.strip()
    if not s.startswith("**") or s.startswith("***"):
        return False
    if len(s) > 220:
        return False
    # Must close bold lead cleanly and have caption text after it
    m = re.match(r"^\*\*([^*\n]{2,64})\*\*\s+\S", s)
    if not m:
        return False
    # Avoid swallowing a bold-led prose paragraph followed by a continuation line on the next line
    # (caller guarantees single-line paragraph). Also avoid swallowing figure header lines like
    # "**Title** *(Eyebrow)*" that introduce a table or next figure.
    if re.search(r"\*\([^)]+\)\*$", s):
        return False
    # Strong plate signal: followed by another image, an italic figure caption, or date/bullet token
    if _match_standalone_image(next_non_empty) is not None:
        return True
    if next_non_empty.startswith("*") and next_non_empty.endswith("*") and not next_non_empty.startswith("**"):
        return True
    if "·" in m.group(1) or re.search(r"\b20\d{2}\b", m.group(1)):
        return True
    return False


def _extract_gallery_grid_urls(post_path: Path) -> set[str]:
    """Return image src paths explicitly grouped inside <div class="wp-gallery-grid">."""
    text = post_path.read_text(encoding="utf-8")
    urls: set[str] = set()
    for block in re.findall(r'<div\s+class="wp-gallery-grid"[^>]*>(.*?)</div>', text, re.S | re.I):
        for src in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', block, re.I):
            urls.add(src.strip())
    return urls


def gfm_to_gutenberg(
    md: str,
    slug: str,
    has_deck: bool = False,
    gallery_urls: set[str] | None = None,
) -> str:
    md = md.strip()
    md = re.sub(r"^\{%\s*raw\s*%\}\s*", "", md)
    md = re.sub(r"\s*\{%\s*endraw\s*%\}$", "", md)
    md = swap_ed_plates_to_pngs(md)
    lines = md.splitlines()

    canonical_url = f"{SITE_URL}/{slug}/"
    blocks: list[str] = [
        wp_paragraph(
            f'<em>Originally published and maintained (with interactive figures, dark mode, and full references) at '
            f'<a href="{canonical_url}">jigyasa-grover.github.io/{slug}/</a>.</em>',
            font_size="small",
        ),
        wp_separator(),
    ]

    i = 0
    n = len(lines)
    deck_note_inserted = False

    def _peek_non_empty(start: int) -> tuple[int, str]:
        k = start
        while k < n and not lines[k].strip():
            k += 1
        return k, (lines[k].strip() if k < n else "")

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontal rule (avoid adjacent double separators)
        if re.match(r"^-{3,}$|^\*{3,}$", stripped):
            if not blocks or blocks[-1] != wp_separator():
                blocks.append(wp_separator())
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            i += 1
            code_lines: list[str] = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            blocks.append(wp_code("\n".join(code_lines)))
            continue

        # Heading
        hm = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            htxt = hm.group(2).strip()
            # Unwrap redundant full-heading **...** bolding for cohesive typography
            htxt = re.sub(r"^\*\*([^*]+)\*\*$", r"\1", htxt)
            blocks.append(wp_heading(lvl, render_inline(htxt, slug)))
            if has_deck and not deck_note_inserted and "Original 2019 Reading-Group Slide Deck" in htxt:
                deck_note_inserted = True
                blocks.append(
                    wp_quote([
                        f'<em>Tip: Prefer an interactive 16:9 slide player with keyboard arrows and zoom? '
                        f'<a href="{canonical_url}#original-2019-reading-group-slide-deck">Open the interactive slide deck on jigyasa-grover.github.io →</a></em>'
                    ])
                )
            i += 1
            continue

        # Standalone YouTube embed or MP4 demo video link -> native WordPress core/embed or core/video
        yt_m = re.match(r"^\[Watch on YouTube\]\((https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11})\)\s*$", stripped)
        if yt_m:
            blocks.append(wp_youtube_embed(yt_m.group(1)))
            blocks.append(wp_spacer(22))
            i += 1
            continue

        vid_m = re.match(r"^\[Watch demo video\]\((https?://[^)\s]+\.(?:mp4|webm|mov))\)\s*$", stripped, re.I)
        if vid_m:
            blocks.append(wp_video(vid_m.group(1)))
            blocks.append(wp_spacer(22))
            i += 1
            continue

        # Standalone Image (or consecutive run of uncaptioned compatible-AR images -> core/gallery)
        im_first = _match_standalone_image(stripped)
        if im_first:
            # Render linked SVG/Colab badges cleanly as bold CTA links rather than stretched full-width images
            if _is_external_badge_img(im_first[1]) and im_first[2]:
                label = html.escape(im_first[0] or "Open resource", quote=False)
                href = html.escape(rewrite_url(im_first[2], slug), quote=True)
                blocks.append(wp_paragraph(f'<a href="{href}"><strong>{label} →</strong></a>'))
                i += 1
                continue
            run: list[tuple[str, str, str, str, bool]] = []  # (url, alt, cap_html, href, is_plate_bold_cap)
            while i < n:
                cur_im = _match_standalone_image(lines[i].strip())
                if not cur_im or _is_external_badge_img(cur_im[1]):
                    break
                alt, raw_url, raw_href = cur_im
                url = rewrite_url(raw_url, slug)
                href = rewrite_url(raw_href, slug) if raw_href else ""
                cap_html = ""
                is_plate_bold = False
                j, nxt = _peek_non_empty(i + 1)
                # Ensure nxt is a single-line paragraph (next line after j is blank or EOF)
                nxt_is_single = j < n and (j + 1 >= n or not lines[j + 1].strip())
                if j < n and nxt_is_single:
                    if nxt.startswith("*") and nxt.endswith("*") and not nxt.startswith("**") and len(nxt) > 2:
                        if not (len(run) >= 1 and run[-1][4]):
                            cap_html = render_inline(nxt[1:-1].strip(), slug)
                            i = j + 1
                        else:
                            i += 1
                    else:
                        _, after_nxt = _peek_non_empty(j + 1)
                        if _is_short_bold_plate_caption(nxt, after_nxt):
                            cap_html = render_inline(nxt, slug)
                            is_plate_bold = True
                            i = j + 1
                        else:
                            i += 1
                else:
                    i += 1
                run.append((url, alt, cap_html, href, is_plate_bold))
                # Continue collecting run only if next non-empty line is another standalone image
                k, peek_next = _peek_non_empty(i)
                nxt_im = _match_standalone_image(peek_next) if k < n else None
                if k < n and nxt_im and not _is_external_badge_img(nxt_im[1]):
                    i = k
                else:
                    break

            # Use core/gallery ONLY for uncaptioned multi-image grids where either it's a slide deck
            # (has_deck=True) OR every image has compatible aspect ratios (<=1.55x spread) so there
            # are no lopsided empty white gaps under short images. Never put captions inside core/gallery.
            # Use 3 columns for 3-image non-deck galleries so the 3rd image doesn't stretch 2x wide.
            all_uncaptioned = all(not item[2] for item in run)
            ars = [ar for ar in (_local_image_aspect_ratio(item[0]) for item in run) if ar is not None]
            compatible_ar = bool(ars) and (max(ars) / max(0.01, min(ars)) <= 1.55)
            in_wp_gallery = bool(gallery_urls) and all(
                any(item[0].endswith(g) for g in gallery_urls) for item in run
            )
            use_gallery = all_uncaptioned and (
                (has_deck and len(run) >= 3)
                or (compatible_ar and (len(run) >= 3 or (len(run) == 2 and in_wp_gallery)))
            )

            if use_gallery:
                cols = 3 if (not has_deck and len(run) == 3) else 2
                gallery_items = [(u, a, "", h) for (u, a, _, h, _) in run]
                blocks.append(wp_gallery(gallery_items, columns=cols))
                blocks.append(wp_spacer(22))
            else:
                for (u, a, c, h, _) in run:
                    blocks.append(wp_image(u, a, c, h))
                    blocks.append(wp_spacer(22))
            continue

        # GFM Table
        if "|" in stripped and i + 1 < n and re.match(r"^\|?[\s:\-|]+\|[\s:\-|]*$", lines[i + 1].strip()):
            hdr = [render_inline(c, slug) for c in parse_table_row(stripped)]
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                row_cells = [render_inline(c, slug) for c in parse_table_row(lines[i])]
                while len(row_cells) < len(hdr):
                    row_cells.append("")
                rows.append(row_cells[: len(hdr)])
                i += 1
            blocks.append(wp_table(hdr, rows))
            blocks.append(wp_spacer(22))
            continue

        # Blockquote
        if stripped.startswith(">"):
            q_paras: list[str] = []
            curr: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                qline = re.sub(r"^>\s?", "", lines[i].strip())
                if not qline:
                    if curr:
                        q_paras.append(render_inline(" ".join(curr), slug))
                        curr = []
                else:
                    curr.append(qline)
                i += 1
            if curr:
                q_paras.append(render_inline(" ".join(curr), slug))
            if q_paras:
                # Never stack two giant Baskerville blockquotes back-to-back (e.g., thesis quote
                # immediately followed by a December 2026 revisit note); render the second as clean prose.
                if blocks and blocks[-1].startswith("<!-- wp:quote"):
                    for qp in q_paras:
                        blocks.append(wp_paragraph(qp))
                else:
                    blocks.append(wp_quote(q_paras))
            continue

        # Unordered or Ordered List (handles both tight and loose Markdown lists + nested sub-bullets cleanly)
        ul_m = re.match(r"^[-*+]\s+(.*)$", stripped)
        ol_m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if ul_m or ol_m:
            ordered = bool(ol_m)
            base_indent = len(line) - len(line.lstrip(" "))
            pat = re.compile(r"^\s*\d+\.\s+(.*)$") if ordered else re.compile(r"^\s*[-*+]\s+(.*)$")
            items: list[str] = []
            while i < n:
                cur_raw = lines[i]
                cur_s = cur_raw.strip()
                cur_indent = len(cur_raw) - len(cur_raw.lstrip(" "))
                if not cur_s:
                    k, _ = _peek_non_empty(i + 1)
                    if k < n and pat.match(lines[k]) and (len(lines[k]) - len(lines[k].lstrip(" "))) <= base_indent:
                        i = k
                        continue
                    break
                sub_m = re.match(r"^\s+(?:[-*+]|\d+\.)\s+(.*)$", cur_raw)
                if sub_m and items and cur_indent > base_indent:
                    items[-1] += "<br/>• " + render_inline(sub_m.group(1).strip(), slug)
                    i += 1
                    continue
                lm = pat.match(cur_raw)
                if lm and (not items or cur_indent <= base_indent):
                    items.append(render_inline(lm.group(1).strip(), slug))
                    i += 1
                elif cur_indent > base_indent and items:
                    items[-1] += " " + render_inline(cur_s, slug)
                    i += 1
                else:
                    break
            if items:
                blocks.append(wp_list(items, ordered))
            else:
                i += 1
            continue

        # Regular Paragraph
        p_lines: list[str] = []
        while i < n:
            cur = lines[i].strip()
            if not cur:
                break
            if p_lines and (
                cur.startswith("```")
                or re.match(r"^#{1,6}\s+", cur)
                or cur.startswith(">")
                or re.match(r"^-{3,}$|^\*{3,}$", cur)
                or _match_standalone_image(cur) is not None
                or re.match(r"^[-*+]\s+", cur)
                or re.match(r"^\d+\.\s+", cur)
            ):
                break
            p_lines.append(cur)
            i += 1
        if p_lines:
            blocks.append(wp_paragraph(render_inline(" ".join(p_lines), slug)))
        else:
            i += 1

    # Avoid double separator when the source post ended with a trailing rule
    while blocks and blocks[-1] == wp_separator():
        blocks.pop()

    blocks.append(wp_separator())
    blocks.append(
        wp_paragraph(
            f'<em>Read the canonical edition (with interactive B1 diagrams, FAQs, and clean Markdown copy) at '
            f'<a href="{canonical_url}">jigyasa-grover.github.io/{slug}/</a>, or explore all technical essays at '
            f'<a href="{SITE_URL}/blog/">jigyasa-grover.github.io/blog/</a>.</em>',
            font_size="small",
        )
    )
    return "\n\n".join(blocks)


def validate_gutenberg(content: str, slug: str) -> None:
    """Assert zero broken links, unswapped SVGs, raw Markdown images, overlay gallery captions, or escaped HTML."""
    rel_links = re.findall(r'href="(?:/|#)[^"]*"', content)
    wp_links = re.findall(r'href="https?://jigyasagrover\.wordpress\.com[^"]*"', content)
    svg_refs = re.findall(r'assets/images/opt/[^"]+\.svg', content)
    no_code = re.sub(r"<pre\b.*?</pre>|<code>.*?</code>", "", content, flags=re.S)
    raw_md_imgs = re.findall(r"!\[[^\]]*\]\(", no_code)
    escaped_html = re.findall(
        r"&lt;/?(?:pre|div|span|aside|figure|figcaption|table|blockquote|section|script|style)\b[^&\n]*&gt;",
        no_code,
        re.I,
    )
    overlay_galleries = [
        g
        for g in re.findall(r"<!-- wp:gallery.*?<!-- /wp:gallery -->", content, re.S)
        if 'class="wp-element-caption"' in g.split("blocks-gallery-caption")[0]
    ]
    stacked_quotes = re.findall(r"<!-- /wp:quote -->\s*<!-- wp:quote -->", content)
    assert not rel_links, f"{slug}: relative links remained: {rel_links[:3]}"
    assert not wp_links, f"{slug}: wordpress.com links remained: {wp_links[:3]}"
    assert not svg_refs, f"{slug}: unswapped SVG refs remained: {svg_refs[:3]}"
    assert not raw_md_imgs, f"{slug}: unparsed markdown images remained: {raw_md_imgs[:3]}"
    assert not escaped_html, f"{slug}: escaped raw HTML leaked: {escaped_html[:3]}"
    assert not overlay_galleries, f"{slug}: core/gallery contained overlaid per-image figcaptions!"
    assert not stacked_quotes, f"{slug}: adjacent stacked wp:quote blocks found!"


def build_payload_for_slug(
    slug: str,
    wp_id: int | None = None,
    date_override: str | None = None,
    has_deck: bool = False,
    mode: str = "summary",
) -> dict[str, Any]:
    post_path = find_post_file(slug)
    twin_path = TWIN_DIR / f"{slug}.md"
    if not twin_path.exists():
        raise FileNotFoundError(
            f"Missing Markdown twin {twin_path}. Run `python3 scripts/sync_markdown_twins.py` first."
        )
    fm = read_post_frontmatter(post_path)
    md = twin_path.read_text(encoding="utf-8")
    if mode == "full":
        gallery_urls = _extract_gallery_grid_urls(post_path)
        content = gfm_to_gutenberg(md, slug, has_deck=has_deck, gallery_urls=gallery_urls)
    else:
        content = gfm_to_summary_gutenberg(md, slug)
    validate_gutenberg(content, slug)
    return {
        "slug": slug,
        "wp_id": wp_id,
        "mode": mode,
        "date": date_override or fm.get("date"),
        "title": fm["title"],
        "canonical_url": f"{SITE_URL}/{slug}/",
        "content": content,
        "chars": len(content),
        "img_count": content.count("<!-- wp:image"),
        "gallery_count": content.count("<!-- wp:gallery"),
        "table_count": content.count("<!-- wp:table"),
        "github_io_links": content.count(SITE_URL),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build WordPress Gutenberg sync payloads from _includes/post-md/*.md")
    parser.add_argument("-o", "--output", required=True, help="Output JSON file path")
    parser.add_argument("--slug", help="Optional single slug to build (supports unmapped new slugs too)")
    parser.add_argument(
        "--mode",
        choices=("summary", "full"),
        default="summary",
        help="Payload mode: 'summary' (canonical-safe executive brief, default) or 'full' (verbatim mirror).",
    )
    args = parser.parse_args()

    by_slug = {entry["slug"]: entry for entry in load_wp_sync_config()["posts"]}
    if args.slug:
        entry = by_slug.get(args.slug, {"slug": args.slug, "wp_id": None})
        targets = [entry]
    else:
        targets = list(by_slug.values())

    payloads = [
        build_payload_for_slug(
            entry["slug"],
            wp_id=entry.get("wp_id"),
            date_override=entry.get("date"),
            has_deck=bool(entry.get("has_deck")),
            mode=args.mode,
        )
        for entry in targets
    ]

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payloads, indent=2, ensure_ascii=False), encoding="utf-8")
    for p in payloads:
        mode = f"UPDATE #{p['wp_id']}" if p["wp_id"] else "CREATE NEW"
        print(
            f"  {mode:12} | {p['slug'][:42]:42} | {p['chars']:6d} ch | "
            f"{p['img_count']:2d} img | {p['gallery_count']} gal | {p['table_count']:2d} tbl"
        )
    print(f"Wrote {len(payloads)} verified WordPress payloads to {out_path}")


if __name__ == "__main__":
    main()
