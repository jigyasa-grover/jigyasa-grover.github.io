#!/usr/bin/env python3
"""Generate clean full-article GitHub-Flavored Markdown bodies for flagship posts.

Writes {% raw %}...{% endraw %} wrapped partials to _includes/post-md/<slug>.md
so GitHub Pages native Jekyll builds serve complete, citable text/markdown twins
without custom Ruby plugins or Liquid escaping collisions.
"""

from __future__ import annotations

from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = REPO_ROOT / "_posts"
PAGES_DIR = REPO_ROOT / "_pages"
OUT_DIR = REPO_ROOT / "_includes" / "post-md"
SITE_URL = "https://jigyasa-grover.github.io"


def discover_indexed_posts() -> list[tuple[str, str]]:
    """Return (slug, filename) for all non-archival indexed posts in _posts/."""
    found: list[tuple[str, str]] = []
    for p in sorted(POSTS_DIR.glob("*.md")):
        txt = p.read_text(encoding="utf-8", errors="replace")
        fm = txt.split("---", 2)[1] if txt.startswith("---") else ""
        if "archival: true" in fm or "noindex: true" in fm or "permalink: /archive/" in fm:
            continue
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", p.stem)
        found.append((slug, p.name))
    return found


def abs_url(url: str) -> str:
    url = (url or "").strip()
    if url.startswith("/"):
        return SITE_URL + url
    return url


def _inline_html_to_md(frag: str) -> str:
    """Convert inline HTML (links, strong, em, code, sup) inside a cell/block to crisp GFM."""
    if not frag:
        return ""
    s = re.sub(r"<!--.*?-->", "", frag, flags=re.S)
    s = re.sub(r"<sup>(.*?)</sup>", r"^\1", s, flags=re.S | re.I)

    def _link_repl(m: re.Match[str]) -> str:
        href = abs_url(unescape(m.group(1)))
        inner = _inline_html_to_md(m.group(2)).strip()
        return f"[{inner}]({href})" if inner and href else inner

    s = re.sub(r'<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', _link_repl, s, flags=re.S | re.I)
    s = re.sub(r"<code\b[^>]*>(.*?)</code>", lambda m: f"`{unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()}`", s, flags=re.S | re.I)
    s = re.sub(r"<(?:strong|b)\b[^>]*>(.*?)</(?:strong|b)>", lambda m: f"**{m.group(1).strip()}**", s, flags=re.S | re.I)
    s = re.sub(r"<(?:em|i)\b[^>]*>(.*?)</(?:em|i)>", lambda m: f"*{m.group(1).strip()}*", s, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>", " ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _md_table(headers: list[str], rows: list[list[str]]) -> str:
    def _esc(cell: str) -> str:
        return cell.replace("|", "\\|").strip()

    lines = [
        "| " + " | ".join(_esc(h) for h in headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for r in rows:
        padded = r + [""] * (len(headers) - len(r))
        lines.append("| " + " | ".join(_esc(c) for c in padded[: len(headers)]) + " |")
    return "\n".join(lines)


def _extract_card_header(frag: str) -> tuple[str, str, str]:
    eyebrow_m = re.search(r'<div class="ed-eyebrow">(.*?)</div>', frag, re.S)
    title_m = re.search(r'<div class="ed-title">(.*?)</div>', frag, re.S)
    sub_m = re.search(r'<p class="ed-sub">(.*?)</p>', frag, re.S)
    return (
        _inline_html_to_md(eyebrow_m.group(1)) if eyebrow_m else "",
        _inline_html_to_md(title_m.group(1)) if title_m else "",
        _inline_html_to_md(sub_m.group(1)) if sub_m else "",
    )


def _extract_figcaption(frag: str) -> str:
    m = re.search(r"<figcaption\b[^>]*>(.*?)</figcaption>", frag, re.S | re.I)
    return _inline_html_to_md(m.group(1)) if m else ""


def _extract_balanced_blocks(frag: str, class_prefix: str) -> list[str]:
    """Extract balanced <div class="class_prefix...">...</div> blocks cleanly regardless of nested divs."""
    blocks: list[str] = []
    pat = re.compile(rf'<div class="{re.escape(class_prefix)}[^"]*">')
    pos = 0
    while True:
        m = pat.search(frag, pos)
        if not m:
            break
        start = m.start()
        depth = 0
        end = len(frag)
        for tm in re.finditer(r"<(/?)div\b[^>]*>", frag[start:], re.I):
            if tm.group(1) == "/":
                depth -= 1
                if depth == 0:
                    end = start + tm.end()
                    break
            else:
                depth += 1
        blocks.append(frag[start:end])
        pos = end
    return blocks


def _render_editorial_figure(frag: str) -> str | None:
    """Serialize bespoke .ed-* infographic figures cleanly into structured GFM tables/blocks."""
    eyebrow, title, sub = _extract_card_header(frag)
    caption = _extract_figcaption(frag)
    head_parts: list[str] = []
    if title:
        prefix = f"**{title}**" + (f" *({eyebrow})*" if eyebrow else "")
        head_parts.append(prefix)
    if sub:
        head_parts.append(sub)

    def _wrap(body_md: str) -> str:
        chunks = []
        if head_parts:
            chunks.append("\n\n".join(head_parts))
        if body_md:
            chunks.append(body_md)
        if caption:
            chunks.append(f"*{caption}*")
        return "\n\n".join(chunks)

    # 1. Dual-Track Timeline Ledger (with optional inset Reader Guide jump-strip)
    if "ed-tl-ledger" in frag:
        rows = []
        for row_m in re.finditer(r'<li class="ed-tl-row">(.*?)</li>', frag, re.S):
            rb = row_m.group(1)
            era = _inline_html_to_md((re.search(r'<div class="ed-tl-era">(.*?)</div>', rb, re.S) or [None, ""])[1])
            build = _inline_html_to_md((re.search(r'<div class="ed-tl-track ed-tl-track--build">(.*?)</div>', rb, re.S) or [None, ""])[1])
            steward = _inline_html_to_md((re.search(r'<div class="ed-tl-track ed-tl-track--steward">(.*?)</div>', rb, re.S) or [None, ""])[1])
            rows.append([era, build, steward])
        if rows:
            ledger_md = _wrap(_md_table(["Era", "Shipping Code & Hardware Traces", "Mentoring, Reviewing & Governance"], rows))
            if "ed-roadmap" in frag:
                rh = re.search(r'<div class="ed-roadmap__head"><span>(.*?)</span><span class="ed-roadmap__sub">(.*?)</span></div>', frag, re.S)
                r_head = f"**{_inline_html_to_md(rh.group(2))}** *({_inline_html_to_md(rh.group(1))})*" if rh else ""
                items: list[str] = []
                for lm in re.finditer(r'<li class="ed-roadmap__item">(.*?)</li>', frag, re.S):
                    lb = lm.group(1)
                    role = _inline_html_to_md((re.search(r'<span class="ed-roadmap__role">(.*?)</span>', lb, re.S) or [None, ""])[1])
                    strong = _inline_html_to_md((re.search(r"<strong>(.*?)</strong>", lb, re.S) or [None, ""])[1])
                    desc = _inline_html_to_md((re.search(r'<span class="ed-roadmap__desc">(.*?)</span>', lb, re.S) or [None, ""])[1])
                    link_m = re.search(r"(<a\b[^>]*>.*?</a>)", lb, re.S)
                    link_md = _inline_html_to_md(link_m.group(1)) if link_m else ""
                    lead = f"**{role} · {strong}:**" if role and strong else f"**{strong or role}:**"
                    tail = f" {link_md}" if link_md else ""
                    items.append(f"- {lead} {desc}{tail}".strip())
                if items:
                    roadmap_md = "\n\n".join(([r_head] if r_head else []) + ["\n".join(items)])
                    return f"{ledger_md}\n\n{roadmap_md}"
            return ledger_md

    # 2. KPI Grid
    if "ed-kpi-grid" in frag:
        rows = []
        for cell_m in re.finditer(r'<li class="ed-kpi-cell[^"]*">(.*?)</li>', frag, re.S):
            cb = cell_m.group(1)
            val = _inline_html_to_md((re.search(r'<div class="ed-kpi-val">(.*?)</div>', cb, re.S) or [None, ""])[1])
            lbl = _inline_html_to_md((re.search(r'<div class="ed-kpi-label">(.*?)</div>', cb, re.S) or [None, ""])[1])
            scope = _inline_html_to_md((re.search(r'<div class="ed-kpi-scope">(.*?)</div>', cb, re.S) or [None, ""])[1])
            rows.append([f"**{val}**", lbl, scope])
        if rows:
            return _wrap(_md_table(["Metric", "Finding", "Scope & Context"], rows))

    # 3. 2026 Ecosystem Policy Shift Grid + Quote Banner
    if "ed-resp-grid" in frag:
        rows = []
        for cm in re.finditer(r'<li class="ed-resp-card">(.*?)</li>', frag, re.S):
            cb = cm.group(1)
            hm = re.search(r'<div class="ed-resp-head">(.*?)<span class="ed-resp-date">(.*?)</span></div>\s*<div>(.*?)</div>', cb, re.S)
            if hm:
                rows.append([_inline_html_to_md(hm.group(1)), _inline_html_to_md(hm.group(2)), _inline_html_to_md(hm.group(3))])
        body_parts = [_md_table(["Project", "Timing", "2026 Governance Change"], rows)] if rows else []
        bq = re.search(r"<blockquote>(.*?)</blockquote>", frag, re.S)
        cite = re.search(r'<div class="ed-resp-cite">(.*?)</div>', frag, re.S)
        if bq:
            quote_md = f"> {_inline_html_to_md(bq.group(1))}"
            if cite:
                quote_md += f"\n>\n> — {_inline_html_to_md(cite.group(1))}"
            body_parts.append(quote_md)
        if body_parts:
            return _wrap("\n\n".join(body_parts))

    # 4. GSoC 2015-2026 Bar Chart
    if "ed-gsoc-grid" in frag:
        rows = []
        for cb in _extract_balanced_blocks(frag, "ed-gsoc-col"):
            cnt = _inline_html_to_md((re.search(r'<span class="ed-gsoc-count">(.*?)</span>', cb, re.S) or [None, ""])[1])
            yr = _inline_html_to_md((re.search(r'<div class="ed-gsoc-year">(.*?)</div>', cb, re.S) or [None, ""])[1])
            tag = _inline_html_to_md((re.search(r'<div class="ed-gsoc-tag[^"]*">(.*?)</div>', cb, re.S) or [None, ""])[1])
            ment = _inline_html_to_md((re.search(r'<span class="ed-gsoc-mentors">(.*?)</span>', cb, re.S) or [None, ""])[1])
            acc = _inline_html_to_md((re.search(r'<span class="ed-gsoc-accepted">(.*?)</span>', cb, re.S) or [None, ""])[1])
            rat = _inline_html_to_md((re.search(r'<span class="ed-gsoc-ratio">(.*?)</span>', cb, re.S) or [None, ""])[1])
            if yr:
                rows.append([yr, cnt, ment, acc, rat, tag])
        if rows:
            return _wrap(_md_table(["Year", "Proposals", "Volunteer Mentors & Admins", "Accepted", "Load Ratio", "Context"], rows))

    # 5. Cloud TPU Log-Scaled Waterfall
    if "ed-wf-list" in frag:
        rows = []
        stages = _extract_balanced_blocks(frag, "ed-wf-stage")
        deltas = [_inline_html_to_md(d) for d in re.findall(r'<div class="ed-wf-delta">(.*?)</div>', frag, re.S)]
        for i, sb in enumerate(stages):
            lm = re.search(r'<div class="ed-wf-label"><strong>(.*?)</strong>\s*<span>(.*?)</span></div>', sb, re.S)
            hm = re.search(r'<div class="ed-wf-bar-head"><span>(.*?)</span>\s*<span>(.*?)</span></div>', sb, re.S)
            stage_name = _inline_html_to_md(lm.group(1)) if lm else ""
            stage_note = _inline_html_to_md(lm.group(2)) if lm else ""
            metric_lbl = _inline_html_to_md(hm.group(1)) if hm else ""
            metric_val = _inline_html_to_md(hm.group(2)) if hm else ""
            change = deltas[i - 1] if i > 0 and i - 1 < len(deltas) else "Baseline"
            rows.append([f"**{stage_name}**", f"{metric_val} ({metric_lbl})", stage_note, change])
        if rows:
            return _wrap(_md_table(["Stage", "Measured Latency", "Configuration", "Optimization Step"], rows))

    # 6. Three Legal Tiers Behind Open AI
    if "ed-tier-grid" in frag:
        rows = []
        for cm in re.finditer(r'<li class="ed-tier-card[^"]*">(.*?)</li>', frag, re.S):
            cb = cm.group(1)
            num = _inline_html_to_md((re.search(r'<span class="ed-tier-num">(.*?)</span>', cb, re.S) or [None, ""])[1])
            ttl = _inline_html_to_md((re.search(r'<div class="ed-tier-title">(.*?)</div>', cb, re.S) or [None, ""])[1])
            ex = _inline_html_to_md((re.search(r'<div class="ed-tier-ex">(.*?)</div>', cb, re.S) or [None, ""])[1])
            chips = ", ".join(_inline_html_to_md(c) for c in re.findall(r'<span class="ed-chip[^"]*">(.*?)</span>', cb, re.S))
            rows.append([f"**{num}**", ttl, ex, chips])
        if rows:
            return _wrap(_md_table(["Tier", "Category", "Examples & Legal Scope", "Coverage"], rows))

    # 7. Three Blind Spots
    if "ed-trio-grid" in frag:
        rows = []
        for cm in re.finditer(r'<li class="ed-trio-card">(.*?)</li>', frag, re.S):
            cb = cm.group(1)
            num = _inline_html_to_md((re.search(r'<span class="ed-trio-num">(.*?)</span>', cb, re.S) or [None, ""])[1])
            ttl = _inline_html_to_md((re.search(r'<div class="ed-trio-title">(.*?)</div>', cb, re.S) or [None, ""])[1])
            body_m = re.search(r'<div class="ed-trio-title">.*?</div>\s*<div>(.*?)</div>', cb, re.S)
            rows.append([num, f"**{ttl}**", _inline_html_to_md(body_m.group(1)) if body_m else ""])
        if rows:
            return _wrap(_md_table(["Dimension", "Blind Spot", "Failure Mode & Fix"], rows))

    # 8. 3-Tier Repro-First Contribution Funnel
    if "ed-funnel-grid" in frag:
        rows = []
        for cm in re.finditer(r'<li class="ed-funnel-step[^"]*">(.*?)</li>', frag, re.S):
            cb = cm.group(1)
            tier = _inline_html_to_md((re.search(r'<div class="ed-funnel-tier">(.*?)</div>', cb, re.S) or [None, ""])[1])
            ttl = _inline_html_to_md((re.search(r'<div class="ed-funnel-title">(.*?)</div>', cb, re.S) or [None, ""])[1])
            bdy = _inline_html_to_md((re.search(r'<div class="ed-funnel-body">(.*?)</div>', cb, re.S) or [None, ""])[1])
            gate = _inline_html_to_md((re.search(r'<div class="ed-funnel-gate">(.*?)</div>', cb, re.S) or [None, ""])[1])
            rows.append([tier, f"**{ttl}**", bdy, gate])
        if rows:
            return _wrap(_md_table(["Tier", "Stage", "Scope", "Enforcement Gate"], rows))

    # 9. 2x2 Maintainer Governance Matrix
    if "ed-matrix-frame" in frag:
        rows = []
        for cb in _extract_balanced_blocks(frag, "ed-matrix-cell"):
            axis = _inline_html_to_md((re.search(r'<div class="ed-matrix-axis-mobile">(.*?)</div>', cb, re.S) or [None, ""])[1])
            top_m = re.search(r'<div class="ed-matrix-top"><strong>(.*?)</strong><span class="ed-matrix-pill[^"]*">(.*?)</span></div>', cb, re.S)
            quad = _inline_html_to_md(top_m.group(1)) if top_m else ""
            pill = _inline_html_to_md(top_m.group(2)) if top_m else ""
            ex = _inline_html_to_md((re.search(r'<div class="ed-matrix-ex">(.*?)</div>', cb, re.S) or [None, ""])[1])
            p_rows = [_inline_html_to_md(p) for p in re.findall(r'<p class="ed-matrix-row">(.*?)</p>', cb, re.S)]
            rows.append([axis, f"**{quad}** ({pill})", ex, " ".join(p_rows)])
        if rows:
            return _wrap(_md_table(["Team & Goal", "Archetype & Gate", "Examples", "Risk & Playbook"], rows))

    # 12. Playbook Card (Both Branches, Merged)
    if "ed-playbook-grid" in frag:
        parts = []
        for col in _extract_balanced_blocks(frag, "ed-play-col"):
            h4 = _inline_html_to_md((re.search(r"<h4>(.*?)</h4>", col, re.S) or [None, ""])[1])
            items = [_inline_html_to_md(li) for li in re.findall(r"<li>(.*?)</li>", col, re.S)]
            if h4:
                parts.append(f"#### {h4}\n\n" + "\n".join(f"- {it}" for it in items))
        mc = re.search(r'<div class="ed-merge-commit">(.*?)</div>', frag, re.S)
        if mc:
            pill_m = re.search(r'<span class="ed-merge-pill">(.*?)</span>', mc.group(1), re.S)
            pill = _inline_html_to_md(pill_m.group(1)) if pill_m else ""
            rest = _inline_html_to_md(re.sub(r'<span class="ed-merge-pill">.*?</span>', "", mc.group(1), flags=re.S))
            parts.append(f"> `{pill}`: {rest}")
        if parts:
            return _wrap("\n\n".join(parts))

    # 10. Literary Git Merge Conflict Callout
    if "ed-conflict" in frag:
        c_body = _inline_html_to_md((re.search(r'<p class="ed-conflict__body ed-conflict__body--contrib">(.*?)</p>', frag, re.S) or [None, ""])[1])
        m_body = _inline_html_to_md((re.search(r'<p class="ed-conflict__body ed-conflict__body--maint">(.*?)</p>', frag, re.S) or [None, ""])[1])
        if c_body or m_body:
            block = f"```diff\n<<<<<<< contributor\n{c_body}\n=======\n{m_body}\n>>>>>>> maintainer\n```"
            return _wrap(block)

    # 11. Editorial Code Card (preserves language class)
    if "ed-code-card" in frag:
        bar_spans = [_inline_html_to_md(s) for s in re.findall(r"<span>(.*?)</span>", (re.search(r'<div class="ed-code-card__bar">(.*?)</div>', frag, re.S) or [None, ""])[1], re.S)]
        code_m = re.search(r'<pre><code(?:\s+class="language-([a-zA-Z0-9_-]+)")?>(.*?)</code></pre>', frag, re.S)
        if code_m:
            lang = code_m.group(1) or ""
            code_txt = unescape(code_m.group(2)).strip("\n")
            header_line = f"**{' — '.join(bar_spans)}**" if bar_spans else ""
            fence = f"```{lang}\n{code_txt}\n```"
            body_md = f"{header_line}\n\n{fence}" if header_line else fence
            return _wrap(body_md)

    # 13. Reader Guide / Audience Roadmap
    if "ed-roadmap" in frag:
        rh = re.search(r'<div class="ed-roadmap__head"><span>(.*?)</span><span class="ed-roadmap__sub">(.*?)</span></div>', frag, re.S)
        r_head = ""
        if rh:
            r_eyebrow = _inline_html_to_md(rh.group(1))
            r_title = _inline_html_to_md(rh.group(2))
            r_head = f"**{r_title}** *({r_eyebrow})*"
        items: list[str] = []
        for lm in re.finditer(r'<li class="ed-roadmap__item">(.*?)</li>', frag, re.S):
            lb = lm.group(1)
            role = _inline_html_to_md((re.search(r'<span class="ed-roadmap__role">(.*?)</span>', lb, re.S) or [None, ""])[1])
            strong = _inline_html_to_md((re.search(r"<strong>(.*?)</strong>", lb, re.S) or [None, ""])[1])
            desc = _inline_html_to_md((re.search(r'<span class="ed-roadmap__desc">(.*?)</span>', lb, re.S) or [None, ""])[1])
            link_m = re.search(r'(<a\b[^>]*>.*?</a>)', lb, re.S)
            link_md = _inline_html_to_md(link_m.group(1)) if link_m else ""
            lead = f"**{role} · {strong}:**" if role and strong else f"**{strong or role}:**"
            tail = f" {link_md}" if link_md else ""
            items.append(f"- {lead} {desc}{tail}".strip())
        if items:
            parts = ([r_head] if r_head else []) + ["\n".join(items)]
            if caption:
                parts.append(f"*{caption}*")
            return "\n\n".join(parts)

    # 14. Comparison Currency Table
    if "ed-currency-table" in frag:
        headers = [_inline_html_to_md(th) for th in re.findall(r"<th\b[^>]*>(.*?)</th>", frag, re.S)]
        rows = []
        tbody_m = re.search(r"<tbody>(.*?)</tbody>", frag, re.S)
        if tbody_m:
            for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>", tbody_m.group(1), re.S):
                cells = [_inline_html_to_md(td) for td in re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)]
                if cells:
                    rows.append(cells)
        if headers and rows:
            return _wrap(_md_table(headers, rows))

    # 15. Editorial Photo Plates (Workbench, Contact Sheet, Asymmetric 2-Up)
    if any(cls in frag for cls in ("ed-workbench-grid", "ed-contact-stack", "ed-plate-asym")):
        frames = _extract_balanced_blocks(frag, "ed-plate-item") + _extract_balanced_blocks(frag, "ed-contact-tile")
        frame_parts: list[str] = []
        for fb in frames:
            img_m = re.search(r"<img\b[^>]*>", fb, re.S | re.I)
            if img_m:
                tag = img_m.group(0)
                src_m = re.search(r'src="([^"]+)"', tag)
                alt_m = re.search(r'alt="([^"]*)"', tag)
                if src_m:
                    src = abs_url(unescape(src_m.group(1)))
                    alt = " ".join(unescape(alt_m.group(1)).split()) if alt_m else ""
                    frame_parts.append(f"![{alt}]({src})")
            lbl_m = re.search(r'<div class="(?:ed-plate-label|ed-tile-cap)">(.*?)</div>', fb, re.S)
            if lbl_m:
                lbl_md = _inline_html_to_md(lbl_m.group(1))
                if lbl_md:
                    frame_parts.append(lbl_md)
        if frame_parts:
            return _wrap("\n\n".join(frame_parts))

    return None


class HTMLToGFM(HTMLParser):
    """Lightweight stdlib HTML-to-GFM converter for migrated WordPress posts and embedded HTML blocks."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip_depth = 0
        self.in_pre = False
        self.in_code = False
        self.pre_lang = ""
        self.pre_buf: list[str] = []
        self.list_stack: list[tuple[str, int]] = []
        self.link_stack: list[tuple[str, list[str]]] = []
        self.in_blockquote = False
        self.in_table = False
        self.table_rows: list[list[str]] = []
        self.curr_row: list[str] | None = None
        self.curr_cell: list[str] | None = None
        self.heading_level = 0
        self.heading_buf: list[str] = []
        self.in_video = False
        self.caption_tag = ""
        self.wp_caption_buf: list[str] = []

    def _emit(self, text: str) -> None:
        if self.skip_depth > 0:
            return
        if self.in_pre:
            self.pre_buf.append(text)
        elif self.curr_cell is not None:
            self.curr_cell.append(text)
        elif self.link_stack:
            self.link_stack[-1][1].append(text)
        elif self.caption_tag:
            self.wp_caption_buf.append(text)
        elif self.heading_level:
            self.heading_buf.append(text)
        else:
            self.out.append(text)

    def _emit_iframe_embed(self, raw_src: str) -> None:
        src = unescape((raw_src or "").strip())
        if not src:
            return
        yt = re.search(r"youtube\.com/embed/([A-Za-z0-9_-]{11})", src)
        if yt:
            self._emit(f"\n\n[Watch on YouTube](https://www.youtube.com/watch?v={yt.group(1)})\n\n")
            return
        ig = re.search(r"instagram\.com/p/([A-Za-z0-9_-]+)", src)
        if ig:
            self._emit(f"\n\n[Watch the Instagram Reel →](https://www.instagram.com/p/{ig.group(1)}/)\n\n")
            return
        li = re.search(r"linkedin\.com/embed/feed/update/([^/?&\"']+)", src)
        if li:
            self._emit(f"\n\n[View embedded LinkedIn post →](https://www.linkedin.com/feed/update/{li.group(1)}/)\n\n")
            return
        amz = re.search(r"read\.amazon\.com/kp/card\?[^\"']*asin=([A-Z0-9]{10})", src, re.I)
        if amz:
            self._emit(f"\n\n[Preview *Sculpting Data for ML* on Amazon →](https://www.amazon.com/dp/{amz.group(1)})\n\n")
            return

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        ad = dict(attrs)
        if tag == "iframe" and self.skip_depth == 0:
            self._emit_iframe_embed(ad.get("src") or "")
            self.skip_depth += 1
            return
        if tag == "video" and self.skip_depth == 0:
            self.in_video = True
            vsrc = (ad.get("src") or "").strip()
            if vsrc:
                self._emit(f"\n\n[Watch demo video]({abs_url(vsrc)})\n\n")
            return
        if tag == "source" and self.in_video and self.skip_depth == 0:
            ssrc = (ad.get("src") or "").strip()
            if ssrc:
                self._emit(f"\n\n[Watch demo video]({abs_url(ssrc)})\n\n")
            return
        if tag in ("script", "style", "iframe", "noscript", "svg"):
            if tag == "svg" and self.skip_depth == 0:
                aria_label = " ".join((ad.get("aria-label") or "").split())
                if aria_label:
                    self._emit(f"\n\n*[Diagram: {aria_label}]*\n\n")
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.heading_level = int(tag[1])
            self.heading_buf = []
        elif tag == "pre":
            self.in_pre = True
            self.pre_lang = ""
            self.pre_buf = []
        elif tag == "code":
            self.in_code = True
            cls = ad.get("class") or ""
            m_lang = re.search(r"language-([a-zA-Z0-9_-]+)", cls)
            if self.in_pre and m_lang:
                self.pre_lang = m_lang.group(1)
            if not self.in_pre:
                self._emit("`")
        elif tag in ("strong", "b"):
            self._emit("**")
        elif tag in ("em", "i"):
            self._emit("*")
        elif tag == "br":
            self._emit("\n")
        elif tag == "hr":
            self._emit("\n\n---\n\n")
        elif tag == "p":
            cls = ad.get("class") or ""
            if "wp-caption-text" in cls:
                self.caption_tag = "p"
                self.wp_caption_buf = []
            elif self.in_blockquote:
                tail = "".join(self.out[-2:]) if self.out else ""
                if not tail.rstrip(" ").endswith(">"):
                    self._emit("\n> ")
            else:
                self._emit("\n\n")
        elif tag == "blockquote" or (tag == "aside" and "ed-revisit" in (ad.get("class") or "")):
            self.in_blockquote = True
            self._emit("\n\n> ")
        elif tag == "ul":
            self.list_stack.append(("ul", 0))
            self._emit("\n")
        elif tag == "ol":
            self.list_stack.append(("ol", 0))
            self._emit("\n")
        elif tag == "li":
            indent = "  " * max(0, len(self.list_stack) - 1)
            if self.list_stack and self.list_stack[-1][0] == "ol":
                kind, idx = self.list_stack[-1]
                idx += 1
                self.list_stack[-1] = (kind, idx)
                self._emit(f"\n{indent}{idx}. ")
            else:
                self._emit(f"\n{indent}- ")
        elif tag == "a":
            href = abs_url(ad.get("href") or "")
            self.link_stack.append((href, []))
        elif tag == "img":
            src = abs_url(ad.get("src") or "")
            alt = (ad.get("alt") or "").strip().replace("\n", " ")
            if src:
                self._emit(f"\n\n![{alt}]({src})\n\n")
        elif tag == "figcaption":
            self.caption_tag = "figcaption"
            self.wp_caption_buf = []
        elif tag in ("header", "footer", "section", "article"):
            self._emit("\n\n")
        elif tag == "div":
            cls = ad.get("class") or ""
            if "ed-plate-zoom" in cls or "ed-wf-axis" in cls:
                self.skip_depth += 1
                return
            if "ed-" in cls:
                self._emit("\n")
        elif tag == "span":
            cls = ad.get("class") or ""
            if "ed-plate-zoom" in cls:
                self.skip_depth += 1
                return
            if "ed-" in cls and (not self.out or not self.out[-1].endswith((" ", "\n"))):
                self._emit(" ")
        elif tag == "table":
            self.in_table = True
            self.table_rows = []
        elif tag == "tr" and self.in_table:
            self.curr_row = []
        elif tag in ("td", "th") and self.curr_row is not None:
            self.curr_cell = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "video" and self.in_video:
            self.in_video = False
            return
        if tag in ("script", "style", "iframe", "noscript", "svg"):
            self.skip_depth = max(0, self.skip_depth - 1)
            return
        if self.skip_depth > 0:
            if tag in ("div", "span"):
                self.skip_depth = max(0, self.skip_depth - 1)
            return

        if self.caption_tag and tag == self.caption_tag:
            self.caption_tag = ""
            raw_cap = " ".join("".join(self.wp_caption_buf).split())
            raw_cap = re.sub(r"\*+", "", raw_cap).strip()
            self.wp_caption_buf = []
            if raw_cap:
                self.out.append(f"\n\n*{raw_cap}*\n\n")
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self.heading_level:
            text = " ".join("".join(self.heading_buf).split())
            if text:
                prefix = "#" * max(2, min(6, self.heading_level))
                self.out.append(f"\n\n{prefix} {text}\n\n")
            self.heading_level = 0
            self.heading_buf = []
        elif tag == "pre" and self.in_pre:
            code = "".join(self.pre_buf).strip("\n")
            lang = self.pre_lang
            self.in_pre = False
            self.pre_lang = ""
            self.pre_buf = []
            self._emit(f"\n\n```{lang}\n{code}\n```\n\n")
        elif tag == "code":
            if not self.in_pre:
                self._emit("`")
            self.in_code = False
        elif tag in ("strong", "b"):
            self._emit("**")
        elif tag in ("em", "i"):
            self._emit("*")
        elif tag == "blockquote" or (tag == "aside" and self.in_blockquote):
            self.in_blockquote = False
            self._emit("\n\n")
        elif tag in ("ul", "ol"):
            if self.list_stack:
                self.list_stack.pop()
            self._emit("\n\n")
        elif tag == "a" and self.link_stack:
            href, buf = self.link_stack.pop()
            label = " ".join("".join(buf).split())
            if label and href:
                self._emit(f"[{label}]({href})")
            elif label:
                self._emit(label)
        elif tag in ("header", "footer", "section", "article"):
            self._emit("\n\n")
        elif tag in ("td", "th") and self.curr_cell is not None and self.curr_row is not None:
            cell = " ".join("".join(self.curr_cell).split()).replace("|", "\\|")
            self.curr_row.append(cell)
            self.curr_cell = None
        elif tag == "tr" and self.curr_row is not None:
            if any(c for c in self.curr_row):
                self.table_rows.append(self.curr_row)
            self.curr_row = None
        elif tag == "table" and self.in_table:
            self.in_table = False
            if self.table_rows:
                ncols = max(len(r) for r in self.table_rows)
                norm = [r + [""] * (ncols - len(r)) for r in self.table_rows]
                lines = [
                    "| " + " | ".join(norm[0]) + " |",
                    "| " + " | ".join(["---"] * ncols) + " |",
                ]
                for row in norm[1:]:
                    lines.append("| " + " | ".join(row) + " |")
                self._emit("\n\n" + "\n".join(lines) + "\n\n")
            self.table_rows = []

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        self._emit(data)

    def get_markdown(self) -> str:
        text = "".join(self.out)
        text = re.sub(r"\*\*\s*\*\*", "", text)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"(?m)^>\s*\n(?=>\s*\S)", "", text)
        text = re.sub(r"(?m)^([ \t]*(?:-|\d+\.))[ \t]*\n+(?=\S)", r"\1 ", text)
        text = re.sub(r"(?m)^\s*-\s*$", "", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()


def normalize_prose_em_dashes(md: str) -> str:
    """Keep generated _includes/post-md/*.md compliant with AGENTS.md prose spacing outside code fences."""
    out_lines = []
    in_fence = False
    for line in md.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if not in_fence:
            line = re.sub(r"([A-Za-z0-9])—([A-Za-z0-9])", r"\1 — \2", line)
            line = re.sub(r"\]\((/(?!/)[^)\s]+)\)", rf"]({SITE_URL}\1)", line)
        out_lines.append(line)
    return "\n".join(out_lines)


def _convert_html_fragment_to_gfm(match: re.Match[str]) -> str:
    frag = match.group(0)
    custom = _render_editorial_figure(frag)
    if custom is not None:
        return f"\n\n{custom}\n\n"
    conv = HTMLToGFM()
    conv.feed(frag)
    md = unescape(conv.get_markdown()).strip()
    return f"\n\n{md}\n\n" if md else "\n\n"


def _replace_media_splits(text: str) -> str:
    """Replace balanced <div class="ed-media-split...">...</div> containers with clean GFM."""
    out = text
    pattern = re.compile(r'<div class="ed-media-split[^"]*">')
    while True:
        m = pattern.search(out)
        if not m:
            break
        start = m.start()
        depth = 0
        pos = start
        end = len(out)
        for tm in re.finditer(r"<(/?)div\b[^>]*>", out[start:], re.I):
            if tm.group(1) == "/":
                depth -= 1
                if depth == 0:
                    end = start + tm.end()
                    break
            else:
                depth += 1
        frag = out[start:end]
        conv = HTMLToGFM()
        conv.feed(frag)
        md = unescape(conv.get_markdown()).strip()
        out = out[:start] + f"\n\n{md}\n\n" + out[end:]
    return out


SVG_SRC_DIR = REPO_ROOT / "assets" / "images" / "opt"
SVG_INC_DIR = REPO_ROOT / "_includes" / "svg"
FIGURE_SVG_RE = re.compile(r"\{%-?\s*include\s+figure-svg\.html\s+(.*?)\s*-?%\}", re.S)


def _replace_figure_svg_includes(raw_body: str, sync_files: bool = True) -> str:
    """Mirror referenced SVGs to _includes/svg/ and render clean GFM image+caption blocks."""
    def _repl(m: re.Match[str]) -> str:
        attrs = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        fname = attrs.get("file", "").strip()
        alt = attrs.get("alt") or attrs.get("title") or fname
        caption = attrs.get("caption", "").strip()
        if sync_files and fname:
            src_svg = SVG_SRC_DIR / fname
            if src_svg.is_file():
                SVG_INC_DIR.mkdir(parents=True, exist_ok=True)
                (SVG_INC_DIR / fname).write_text(src_svg.read_text(encoding="utf-8"), encoding="utf-8")
        if not fname:
            return ""
        url = abs_url(f"/assets/images/opt/{fname}")
        lines = [f"![{alt}]({url})"]
        if caption:
            lines.append(f"*{_inline_html_to_md(caption)}*")
        return "\n\n" + "\n\n".join(lines) + "\n\n"

    return FIGURE_SVG_RE.sub(_repl, raw_body)


def _preformatted_to_quote(match: re.Match[str]) -> str:
    raw = unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()
    if not raw:
        return "\n\n"
    lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
    return "\n\n" + "\n>\n".join(f"> {ln}" for ln in lines) + "\n\n"


def _aside_revisit_to_quote(match: re.Match[str]) -> str:
    body_md = _inline_html_to_md(match.group(1))
    return f"\n\n> {body_md}\n\n" if body_md else "\n\n"


def convert_post_body(raw_body: str) -> str:
    body = _replace_figure_svg_includes(raw_body.strip(), sync_files=True)
    body_stripped = re.sub(r"<figure\b[^>]*>.*?</figure>", "", body, flags=re.S | re.I)
    body_stripped = re.sub(
        r'<blockquote\b[^>]*class="[^"]*twitter-tweet[^"]*"[^>]*>.*?</blockquote>(?:\s*<script\b[^>]*platform\.twitter\.com/widgets\.js[^>]*></script>)?',
        "",
        body_stripped,
        flags=re.S | re.I,
    )
    body_stripped = _replace_media_splits(body_stripped)
    html_block_count = len(re.findall(r"<(?:p|h[1-6]|div|figure|table|ul|ol|blockquote)\b", body, re.I))
    is_markdown_authored = bool(re.search(r"^##\s+", body_stripped, re.M)) and not bool(
        re.search(r"<p[\s>]", body_stripped, re.I)
    )

    if html_block_count < 3 or is_markdown_authored:
        clean = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        clean = _replace_media_splits(clean)
        clean = re.sub(r"<figure\b[^>]*>.*?</figure>", _convert_html_fragment_to_gfm, clean, flags=re.S | re.I)
        clean = re.sub(
            r'<blockquote\b[^>]*class="[^"]*twitter-tweet[^"]*"[^>]*>.*?</blockquote>(?:\s*<script\b[^>]*platform\.twitter\.com/widgets\.js[^>]*></script>)?',
            _convert_html_fragment_to_gfm,
            clean,
            flags=re.S | re.I,
        )
        clean = re.sub(r'<aside\b[^>]*class="[^"]*ed-revisit[^"]*"[^>]*>(.*?)</aside>', _aside_revisit_to_quote, clean, flags=re.S | re.I)
        clean = re.sub(r'<pre\b[^>]*class="[^"]*wp-block-preformatted[^"]*"[^>]*>(.*?)</pre>', _preformatted_to_quote, clean, flags=re.S | re.I)
        clean = re.sub(r"\{:[^}\n]+\}", "", clean)
        clean = re.sub(r"<sup>(.*?)</sup>", r"^\1", clean, flags=re.I)
        clean = re.sub(r"\n{3,}", "\n\n", clean).strip()
        return normalize_prose_em_dashes(clean)

    conv = HTMLToGFM()
    conv.feed(body)
    clean = unescape(conv.get_markdown())
    return normalize_prose_em_dashes(clean)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    posts = discover_indexed_posts()
    for slug, filename in posts:
        src = POSTS_DIR / filename
        text = src.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        raw_body = parts[2] if len(parts) >= 3 else text
        raw_body = re.sub(r"\{%-?\s*(?:raw|endraw)\s*-?%\}", "", raw_body)
        md_body = convert_post_body(raw_body)
        fence_count = sum(1 for ln in md_body.splitlines() if ln.strip().startswith("```"))
        if fence_count % 2 != 0:
            md_body = md_body.rstrip() + "\n```\n"
        out_path = OUT_DIR / f"{slug}.md"
        out_path.write_text("{% raw %}\n" + md_body + "\n{% endraw %}\n", encoding="utf-8")

        page_twin = PAGES_DIR / f"md-post-{slug}.txt"
        page_twin.write_text(
            f"---\nlayout: null\npermalink: /{slug}.md\nsitemap: false\n---\n"
            f'{{% include post-markdown-twin.md post_url="/{slug}/" slug="{slug}" %}}\n',
            encoding="utf-8",
        )
        words = len(md_body.split())
        print(f"  {slug:60s} -> {len(md_body):6d} B | {words:5d} words")


if __name__ == "__main__":
    main()
