#!/usr/bin/env python3
"""
Google Search Console Monthly Striking-Distance & Decay Triage Script.

Zero-dependency Python 3.9+ stdlib script that ingests standard Google Search
Console CSV exports (Queries.csv and/or Pages.csv) and flags high-signal
opportunities for manual human review:
  1. Striking-distance queries (Avg Position 4.0–15.0, low CTR) -> FAQ / essay / snippet targets
  2. High-impression, low-CTR pages -> title & meta description refinement candidates
  3. Month-over-month decaying pages & queries (when --prev-pages / --prev-queries are provided)
     -> genuine technical refresh candidates (never fake-freshness date bumps)

Examples:
  python3 scripts/gsc_triage.py --queries ~/Downloads/Queries.csv --pages ~/Downloads/Pages.csv
  python3 scripts/gsc_triage.py --queries curr_q.csv --prev-queries prev_q.csv --pages curr_p.csv --prev-pages prev_p.csv --out scripts/gsc_reports/2026-12-triage.md
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
from pathlib import Path
from typing import Dict, List, Optional

ROOT = Path(__file__).resolve().parent.parent


def _parse_int(val: str) -> int:
    cleaned = val.strip().replace(",", "")
    return int(float(cleaned)) if cleaned else 0


def _parse_float(val: str) -> float:
    cleaned = val.strip().replace(",", "").rstrip("%")
    return float(cleaned) if cleaned else 0.0


def _parse_ctr(val: str) -> float:
    """Return CTR as a decimal ratio (e.g., '2.5%' -> 0.025, '0.025' -> 0.025)."""
    s = val.strip()
    if not s:
        return 0.0
    if s.endswith("%"):
        return _parse_float(s) / 100.0
    num = _parse_float(s)
    return num / 100.0 if num > 1.0 else num


def load_gsc_csv(path: Path) -> List[Dict[str, object]]:
    """Parse standard GSC Queries.csv or Pages.csv export (handles UTF-8 BOM)."""
    rows: List[Dict[str, object]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError(f"{path}: empty CSV or missing header row")

        key_col: Optional[str] = None
        for candidate in ("Top queries", "Query", "Top pages", "Page", "URL"):
            if candidate in reader.fieldnames:
                key_col = candidate
                break
        if key_col is None:
            key_col = reader.fieldnames[0]

        for raw in reader:
            label = (raw.get(key_col) or "").strip()
            if not label:
                continue
            rows.append(
                {
                    "key": label,
                    "clicks": _parse_int(raw.get("Clicks", "0")),
                    "impressions": _parse_int(raw.get("Impressions", "0")),
                    "ctr": _parse_ctr(raw.get("CTR", "0")),
                    "position": _parse_float(raw.get("Position", "0")),
                }
            )
    return rows


def find_striking_distance(
    queries: List[Dict[str, object]],
    min_pos: float = 4.0,
    max_pos: float = 15.0,
    max_ctr: float = 0.03,
    min_impressions: int = 1,
) -> List[Dict[str, object]]:
    hits = [
        q
        for q in queries
        if min_pos <= float(q["position"]) <= max_pos
        and float(q["ctr"]) <= max_ctr
        and int(q["impressions"]) >= min_impressions
    ]
    return sorted(hits, key=lambda x: (-int(x["impressions"]), float(x["position"])))


def find_low_ctr_pages(
    pages: List[Dict[str, object]],
    max_pos: float = 12.0,
    max_ctr: float = 0.02,
    min_impressions: int = 10,
) -> List[Dict[str, object]]:
    hits = [
        p
        for p in pages
        if 0 < float(p["position"]) <= max_pos
        and float(p["ctr"]) <= max_ctr
        and int(p["impressions"]) >= min_impressions
    ]
    return sorted(hits, key=lambda x: (-int(x["impressions"]), float(x["ctr"])))


def find_decay(
    curr: List[Dict[str, object]],
    prev: List[Dict[str, object]],
    min_prev_impressions: int = 10,
    pos_drop_threshold: float = 2.0,
    click_drop_ratio: float = 0.25,
) -> List[Dict[str, object]]:
    curr_map = {str(r["key"]): r for r in curr}
    decays: List[Dict[str, object]] = []
    for p in prev:
        key = str(p["key"])
        prev_imp = int(p["impressions"])
        if prev_imp < min_prev_impressions:
            continue
        c = curr_map.get(key)
        prev_pos = float(p["position"])
        prev_clicks = int(p["clicks"])

        if c is None:
            decays.append(
                {
                    "key": key,
                    "reason": "dropped_out",
                    "prev_pos": prev_pos,
                    "curr_pos": None,
                    "prev_clicks": prev_clicks,
                    "curr_clicks": 0,
                    "prev_impressions": prev_imp,
                    "curr_impressions": 0,
                }
            )
            continue

        curr_pos = float(c["position"])
        curr_clicks = int(c["clicks"])
        curr_imp = int(c["impressions"])
        pos_delta = curr_pos - prev_pos  # positive = worse rank
        click_dropped = prev_clicks >= 4 and curr_clicks <= prev_clicks * (1.0 - click_drop_ratio)

        if pos_delta >= pos_drop_threshold or click_dropped:
            reasons: List[str] = []
            if pos_delta >= pos_drop_threshold:
                reasons.append(f"rank {pos_delta:+.1f}")
            if click_dropped:
                reasons.append(f"clicks {prev_clicks}->{curr_clicks}")
            decays.append(
                {
                    "key": key,
                    "reason": ", ".join(reasons),
                    "prev_pos": prev_pos,
                    "curr_pos": curr_pos,
                    "prev_clicks": prev_clicks,
                    "curr_clicks": curr_clicks,
                    "prev_impressions": prev_imp,
                    "curr_impressions": curr_imp,
                }
            )

    return sorted(decays, key=lambda x: (-int(x["prev_impressions"]), -int(x["prev_clicks"])))


def render_report(
    queries: Optional[List[Dict[str, object]]],
    pages: Optional[List[Dict[str, object]]],
    prev_queries: Optional[List[Dict[str, object]]],
    prev_pages: Optional[List[Dict[str, object]]],
    min_impressions: int,
    top_n: int,
) -> str:
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    lines: List[str] = [f"# Search Console Triage Report ({today})", ""]

    if queries is not None:
        sd = find_striking_distance(queries, min_impressions=min_impressions)[:top_n]
        lines.append("## 1. Striking-Distance Queries (Pos 4.0–15.0, CTR <= 3%)")
        lines.append("")
        if sd:
            lines.append("| Query | Impressions | Clicks | CTR | Avg Pos |")
            lines.append("| --- | ---: | ---: | ---: | ---: |")
            for r in sd:
                lines.append(
                    f"| `{r['key']}` | {r['impressions']} | {r['clicks']} | "
                    f"{float(r['ctr'])*100:.2f}% | {float(r['position']):.2f} |"
                )
        else:
            lines.append("_No queries matched the striking-distance thresholds._")
        lines.append("")

    if pages is not None:
        low_ctr = find_low_ctr_pages(pages, min_impressions=max(min_impressions, 10))[:top_n]
        lines.append("## 2. High-Impression, Low-CTR Pages (Pos <= 12.0, CTR <= 2%)")
        lines.append("")
        if low_ctr:
            lines.append("| Page | Impressions | Clicks | CTR | Avg Pos |")
            lines.append("| --- | ---: | ---: | ---: | ---: |")
            for r in low_ctr:
                lines.append(
                    f"| {r['key']} | {r['impressions']} | {r['clicks']} | "
                    f"{float(r['ctr'])*100:.2f}% | {float(r['position']):.2f} |"
                )
        else:
            lines.append("_No pages matched the low-CTR thresholds._")
        lines.append("")

    if pages is not None and prev_pages is not None:
        decayed_pages = find_decay(pages, prev_pages)[:top_n]
        lines.append("## 3. Decaying Pages (Genuine Refresh Candidates)")
        lines.append("")
        if decayed_pages:
            lines.append("| Page | Signal | Prev Pos -> Curr Pos | Prev Clicks -> Curr Clicks | Prev Imp -> Curr Imp |")
            lines.append("| --- | --- | ---: | ---: | ---: |")
            for d in decayed_pages:
                curr_p = f"{d['curr_pos']:.2f}" if d["curr_pos"] is not None else "n/a"
                lines.append(
                    f"| {d['key']} | `{d['reason']}` | {d['prev_pos']:.2f} -> {curr_p} | "
                    f"{d['prev_clicks']} -> {d['curr_clicks']} | {d['prev_impressions']} -> {d['curr_impressions']} |"
                )
        else:
            lines.append("_No significant page decay detected vs. previous period._")
        lines.append("")

    if queries is not None and prev_queries is not None:
        decayed_queries = find_decay(queries, prev_queries)[:top_n]
        lines.append("## 4. Decaying Queries")
        lines.append("")
        if decayed_queries:
            lines.append("| Query | Signal | Prev Pos -> Curr Pos | Prev Imp -> Curr Imp |")
            lines.append("| --- | --- | ---: | ---: |")
            for d in decayed_queries:
                curr_p = f"{d['curr_pos']:.2f}" if d["curr_pos"] is not None else "n/a"
                lines.append(
                    f"| `{d['key']}` | `{d['reason']}` | {d['prev_pos']:.2f} -> {curr_p} | "
                    f"{d['prev_impressions']} -> {d['curr_impressions']} |"
                )
        else:
            lines.append("_No significant query decay detected vs. previous period._")
        lines.append("")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Triage Google Search Console CSV exports for striking-distance and decay signals.")
    parser.add_argument("--queries", type=Path, default=None, help="Current period Queries.csv from GSC")
    parser.add_argument("--pages", type=Path, default=None, help="Current period Pages.csv from GSC")
    parser.add_argument("--prev-queries", type=Path, default=None, help="Previous period Queries.csv for decay diff")
    parser.add_argument("--prev-pages", type=Path, default=None, help="Previous period Pages.csv for decay diff")
    parser.add_argument("--min-impressions", type=int, default=1, help="Minimum impressions for striking-distance queries")
    parser.add_argument("--top", type=int, default=20, help="Max rows per section")
    parser.add_argument("--out", type=Path, default=None, help="Optional Markdown output path (default: stdout)")
    args = parser.parse_args()

    if not args.queries and not args.pages:
        parser.print_help(sys.stderr)
        return 2

    queries = load_gsc_csv(args.queries) if args.queries else None
    pages = load_gsc_csv(args.pages) if args.pages else None
    prev_queries = load_gsc_csv(args.prev_queries) if args.prev_queries else None
    prev_pages = load_gsc_csv(args.prev_pages) if args.prev_pages else None

    report = render_report(
        queries=queries,
        pages=pages,
        prev_queries=prev_queries,
        prev_pages=prev_pages,
        min_impressions=args.min_impressions,
        top_n=args.top,
    )

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report, encoding="utf-8")
        print(f"Wrote GSC triage report: {args.out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

