#!/usr/bin/env python3
"""Convert synced GFM blog posts (_includes/post-md/*.md) into WordPress Gutenberg block payloads.

Guarantees:
- Uses only registered WordPress core blocks (paragraph, heading, list/list-item,
  quote, code, table, image, separator) so posts remain fully editable in Block Editor.
- Rewrites all relative URLs, #fragment links, and legacy jigyasagrover.wordpress.com
  post links to canonical https://jigyasa-grover.github.io/... URLs.
- Replaces inline B1 SVGs with 2x Retina PNGs hosted under
  https://jigyasa-grover.github.io/assets/images/opt/wp-png/<name>.png.
- Prepends and appends clean canonical attribution notices pointing to jigyasa-grover.github.io.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = REPO_ROOT / "_posts"
TWIN_DIR = REPO_ROOT / "_includes" / "post-md"
WP_PNG_DIR = REPO_ROOT / "assets" / "images" / "opt" / "wp-png"
SITE_URL = "https://jigyasa-grover.github.io"

# Canonical map of the 19 upgraded posts -> WordPress.com post ID (None = create new)
WP_SYNC_MAP: list[dict] = [
    # 2026 Flagship Posts (all 6 synced with live WP IDs)
    {"slug": "OpenSourceInTheEraOfAI", "wp_id": 3847, "date": "2026-12-01T12:00:00"},
    {"slug": "TechnicalAdvisoryBoardsDevToolsGTM", "wp_id": 3846, "date": "2026-11-27T12:00:00"},
    {"slug": "TorchTPUDoctor", "wp_id": 3820},
    {"slug": "ProofOfWork", "wp_id": 3790},
    {"slug": "StartupOnAShoestring", "wp_id": 3749},
    {"slug": "KineticFinetuningOnCloudTPU", "wp_id": 3708},
    # Wave 1 Evergreen Pillars
    {"slug": "DifferentialPrivacy", "wp_id": 3142},
    {"slug": "PrivacyPreservingML1", "wp_id": 3134},
    {"slug": "Data-Cascades", "wp_id": 3099},
    # Wave 2 High-Ceiling + Active
    {"slug": "TrustAtTopSpeed", "wp_id": 3633},
    {"slug": "ColabVSCodeExtension", "wp_id": 3576},
    {"slug": "CriticsCutMultilingualContextADKAgent", "wp_id": 3540},
    {"slug": "SmarterThanA5thGrader-LLMComparatorOnGoogleVertexAI", "wp_id": 3427},
    {"slug": "BookBuddyInteractiveStorytellingUsingAGemmaBasedRAG", "wp_id": 3369},
    {"slug": "BifocalPerspectiveOfCAS", "wp_id": 3269},
    {"slug": "perceiving-python-programming-paradigms", "wp_id": 2900},
    # Wave 3 CTR & DIEN Series
    {"slug": "research-reading-approaches-to-click-through-rate-estimation-1-x", "wp_id": 2942, "has_deck": True},
    {"slug": "research-reading-approaches-to-click-through-rate-estimation-2-x", "wp_id": 2968, "has_deck": True},
    {"slug": "research-reading-approaches-to-click-through-rate-estimation-3-x", "wp_id": 2996, "has_deck": True},
]

# Legacy WordPress URL -> canonical GitHub Pages URL fallback map
WP_LEGACY_URL_MAP = {
    "research-reading-approaches-to-click-through-rate-estimation-1-x": f"{SITE_URL}/research-reading-approaches-to-click-through-rate-estimation-1-x/",
    "research-reading-approaches-to-click-through-rate-estimation-2-x": f"{SITE_URL}/research-reading-approaches-to-click-through-rate-estimation-2-x/",
    "research-reading-approaches-to-click-through-rate-estimation-3-x": f"{SITE_URL}/research-reading-approaches-to-click-through-rate-estimation-3-x/",
    "perceiving-python-programming-paradigms": f"{SITE_URL}/perceiving-python-programming-paradigms/",
}


def find_post_file(slug: str) -> Path:
    matches = list(POSTS_DIR.glob(f"*-{slug}.md"))
    if not matches:
        raise FileNotFoundError(f"No post file found in _posts/ for slug {slug}")
    return matches[0]


def read_post_title(post_path: Path) -> str:
    txt = post_path.read_text(encoding="utf-8")
    fm = txt.split("---", 2)[1] if txt.startswith("---") else ""
    m = re.search(r'^title:\s*(.+)$', fm, re.M)
    if not m:
        return post_path.stem
    raw = m.group(1).strip()
    if (raw.startswith('"') and raw.endswith('"')) or (raw.startswith("'") and raw.endswith("'")):
        raw = raw[1:-1]
    return raw.strip()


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
    s = html.escape(text, quote=False)
    # Restore temporary markers untouched (they have no HTML special chars)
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


def wp_paragraph(inner_html: str) -> str:
    return f"<!-- wp:paragraph -->\n<p>{inner_html}</p>\n<!-- /wp:paragraph -->"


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


def wp_image(url: str, alt: str, caption_html: str = "") -> str:
    u = html.escape(url, quote=True)
    a = html.escape(alt, quote=True)
    cap = f'<figcaption class="wp-element-caption">{caption_html}</figcaption>' if caption_html else ""
    return (
        '<!-- wp:image {"sizeSlug":"large"} -->\n'
        f'<figure class="wp-block-image size-large"><img src="{u}" alt="{a}"/>{cap}</figure>\n'
        "<!-- /wp:image -->"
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
        '<!-- wp:table -->\n'
        f'<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></figure>\n'
        "<!-- /wp:table -->"
    )


def parse_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    # Split on unescaped |
    cells = re.split(r"(?<!\\)\|", s)
    return [c.replace("\\|", "|").strip() for c in cells]


def gfm_to_gutenberg(md: str, slug: str, has_deck: bool = False) -> str:
    md = md.strip()
    md = re.sub(r"^\{%\s*raw\s*%\}\s*", "", md)
    md = re.sub(r"\s*\{%\s*endraw\s*%\}$", "", md)
    lines = md.splitlines()

    canonical_url = f"{SITE_URL}/{slug}/"
    blocks: list[str] = [
        wp_quote([
            f'<em>Originally published and maintained (with interactive figures, dark mode, and full references) at '
            f'<a href="{canonical_url}">jigyasa-grover.github.io/{slug}/</a>.</em>'
        ])
    ]

    i = 0
    n = len(lines)
    deck_note_inserted = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$|^\*{3,}$", stripped):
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
            blocks.append(wp_heading(lvl, render_inline(htxt, slug)))
            if has_deck and not deck_note_inserted and "Original 2019 Reading-Group Slide Deck" in htxt:
                deck_note_inserted = True
                blocks.append(
                    wp_quote([
                        f'<em>Tip: Prefer an interactive 16:9 slide player with keyboard arrows and a contact sheet? '
                        f'<a href="{canonical_url}#original-2019-reading-group-slide-deck">Open the interactive slide deck on jigyasa-grover.github.io →</a></em>'
                    ])
                )
            i += 1
            continue

    # Standalone Image or Linked Image (with optional *Caption* line right below)
        im_linked = re.match(r"^\[!\[([^\]]*)\]\(([^)\s]+)\)\]\(([^)\s]+)\)\s*$", stripped)
        im_plain = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$", stripped)
        if im_linked or im_plain:
            m_im = im_linked or im_plain
            alt = m_im.group(1).strip()
            url = rewrite_url(m_im.group(2).strip(), slug)
            cap_html = ""
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                nxt = lines[j].strip()
                if nxt.startswith("*") and nxt.endswith("*") and not nxt.startswith("**") and len(nxt) > 2:
                    cap_html = render_inline(nxt[1:-1].strip(), slug)
                    i = j + 1
                else:
                    i += 1
            else:
                i += 1
            blocks.append(wp_image(url, alt, cap_html))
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
                blocks.append(wp_quote(q_paras))
            continue

        # Unordered or Ordered List
        ul_m = re.match(r"^[-*+]\s+(.*)$", stripped)
        ol_m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if ul_m or ol_m:
            ordered = bool(ol_m)
            pat = re.compile(r"^\s*\d+\.\s+(.*)$") if ordered else re.compile(r"^\s*[-*+]\s+(.*)$")
            items: list[str] = []
            while i < n:
                lm = pat.match(lines[i])
                if lm:
                    items.append(render_inline(lm.group(1).strip(), slug))
                    i += 1
                elif lines[i].strip() and lines[i].startswith("  ") and items:
                    # Continuation or sub-bullet folded neatly
                    sub = re.sub(r"^\s*[-*+]\s+", " — ", lines[i].strip())
                    items[-1] += " " + render_inline(sub, slug)
                    i += 1
                else:
                    break
            blocks.append(wp_list(items, ordered))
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
                or re.match(r"^\[?!\[([^\]]*)\]\(([^)\s]+)\)", cur)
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

    blocks.append(wp_separator())
    blocks.append(
        wp_paragraph(
            f'<em>Read the canonical edition (with interactive B1 diagrams, FAQs, and clean Markdown copy) at '
            f'<a href="{canonical_url}">jigyasa-grover.github.io/{slug}/</a>, or explore all technical essays at '
            f'<a href="{SITE_URL}/blog/">jigyasa-grover.github.io/blog/</a>.</em>'
        )
    )
    return "\n\n".join(blocks)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build WordPress Gutenberg sync payloads from _includes/post-md/*.md")
    parser.add_argument("-o", "--output", required=True, help="Output JSON file path")
    parser.add_argument("--slug", help="Optional single slug to build")
    args = parser.parse_args()

    payloads = []
    for entry in WP_SYNC_MAP:
        slug = entry["slug"]
        if args.slug and args.slug != slug:
            continue
        post_path = find_post_file(slug)
        twin_path = TWIN_DIR / f"{slug}.md"
        title = read_post_title(post_path)
        md = twin_path.read_text(encoding="utf-8")
        content = gfm_to_gutenberg(md, slug, has_deck=bool(entry.get("has_deck")))

        # Sanity verification: zero relative hrefs, zero inline <svg>, zero wordpress.com internal links, zero raw markdown imgs
        rel_links = re.findall(r'href="(?:/|#)[^"]*"', content)
        wp_links = re.findall(r'href="https?://jigyasagrover\.wordpress\.com[^"]*"', content)
        svg_refs = re.findall(r'assets/images/opt/[^"]+\.svg', content)
        no_code = re.sub(r"<pre\b.*?</pre>|<code>.*?</code>", "", content, flags=re.S)
        raw_md_imgs = re.findall(r"!\[[^\]]*\]\(", no_code)
        assert not rel_links, f"{slug}: relative links remained: {rel_links[:3]}"
        assert not wp_links, f"{slug}: wordpress.com links remained: {wp_links[:3]}"
        assert not svg_refs, f"{slug}: unswapped SVG refs remained: {svg_refs[:3]}"
        assert not raw_md_imgs, f"{slug}: unparsed markdown images remained: {raw_md_imgs[:3]}"

        payloads.append(
            {
                "slug": slug,
                "wp_id": entry["wp_id"],
                "date": entry.get("date"),
                "title": title,
                "canonical_url": f"{SITE_URL}/{slug}/",
                "content": content,
                "chars": len(content),
                "img_count": content.count("<!-- wp:image"),
                "github_io_links": content.count("https://jigyasa-grover.github.io"),
            }
        )

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payloads, indent=2, ensure_ascii=False), encoding="utf-8")
    for p in payloads:
        mode = f"UPDATE #{p['wp_id']}" if p["wp_id"] else "CREATE NEW"
        print(f"  {mode:12} | {p['slug'][:44]:44} | {p['chars']:6d} chars | {p['img_count']:2d} imgs | {p['github_io_links']:2d} github.io links")
    print(f"Wrote {len(payloads)} verified WordPress payloads to {out_path}")


if __name__ == "__main__":
    main()
