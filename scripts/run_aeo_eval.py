#!/usr/bin/env python3
"""
Monthly AEO / AI-Search Citation Evaluator for jigyasa-grover.github.io.

Zero-dependency Python 3.9+ stdlib script that evaluates unbranded buyer-decision
prompts defined in scripts/aeo_prompts.yml across search-grounded LLM APIs
(Gemini Interactions API + Google Search, OpenAI Responses Web Search, Perplexity Sonar),
classifies site citations vs. entity mentions vs. misses, aggregates EARN/CONTEST gaps,
and diffs month-over-month snapshots.

Examples:
  python3 scripts/run_aeo_eval.py --dry-run
  python3 scripts/run_aeo_eval.py --manual-checklist
  GEMINI_API_KEY=... python3 scripts/run_aeo_eval.py --engines gemini
  GEMINI_API_KEY=... python3 scripts/run_aeo_eval.py --track gsc_proven_queries
  python3 scripts/run_aeo_eval.py --diff scripts/aeo_reports/2026-11.json scripts/aeo_reports/2026-12.json
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SUITE = ROOT / "scripts" / "aeo_prompts.yml"
DEFAULT_OUT_DIR = ROOT / "scripts" / "aeo_reports"
SITE_DIR = ROOT / "_site"

URL_RE = re.compile(r"https?://[^\s\)\]>\"'`]+")
REDIRECT_HOSTS = {
    "vertexaisearch.cloud.google.com",
    "grounding.googleapis.com",
}
DOMAIN_LIKE_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9-]+)+$", re.IGNORECASE)


def _unquote(value: str) -> str:
    val = value.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        return val[1:-1]
    return val


def load_prompt_suite(path: Path) -> Dict[str, Any]:
    """Load scripts/aeo_prompts.yml using PyYAML if available, else a strict stdlib parser."""
    raw = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw)
        if isinstance(data, dict):
            return data
    except ImportError:
        pass

    data: Dict[str, Any] = {}
    current_top_key: Optional[str] = None
    current_track: Optional[str] = None
    in_track_prompts = False

    for lineno, line in enumerate(raw.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        indent = len(line) - len(line.lstrip(" "))

        if indent == 0:
            current_track = None
            in_track_prompts = False
            if ":" not in stripped:
                raise ValueError(f"{path}:{lineno}: expected top-level key: value")
            key, rest = stripped.split(":", 1)
            key = key.strip()
            rest = rest.strip()
            current_top_key = key
            if rest:
                data[key] = _unquote(rest)
            else:
                data[key] = {} if key == "tracks" else []
            continue

        if current_top_key in ("engines", "brand_signals") and indent == 2 and stripped.startswith("- "):
            assert isinstance(data[current_top_key], list)
            data[current_top_key].append(_unquote(stripped[2:]))
            continue

        if current_top_key == "tracks":
            tracks = data.setdefault("tracks", {})
            assert isinstance(tracks, dict)
            if indent == 2 and stripped.endswith(":"):
                current_track = stripped[:-1].strip()
                tracks[current_track] = {"prompts": []}
                in_track_prompts = False
                continue
            if current_track is None:
                raise ValueError(f"{path}:{lineno}: nested field outside track definition")
            if indent == 4 and ":" in stripped:
                key, rest = stripped.split(":", 1)
                key = key.strip()
                rest = rest.strip()
                if key == "prompts":
                    tracks[current_track]["prompts"] = []
                    in_track_prompts = True
                else:
                    tracks[current_track][key] = _unquote(rest)
                    in_track_prompts = False
                continue
            if indent == 6 and in_track_prompts and stripped.startswith("- "):
                tracks[current_track]["prompts"].append(_unquote(stripped[2:]))
                continue

        raise ValueError(f"{path}:{lineno}: unsupported YAML syntax: {line!r}")

    return data


def normalize_url(url: str) -> str:
    cleaned = url.strip().rstrip(".,;:!?)\"'`")
    parsed = urllib.parse.urlsplit(cleaned)
    if not parsed.scheme or not parsed.netloc:
        return cleaned
    path = parsed.path or "/"
    if not path.endswith("/") and "." not in Path(path).name:
        path += "/"
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}{path}"


def extract_domain(url: str, fallback_title: str = "") -> str:
    parsed = urllib.parse.urlsplit(url.strip())
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    if host in REDIRECT_HOSTS or not host:
        title_clean = fallback_title.strip().lower()
        if title_clean.startswith("www."):
            title_clean = title_clean[4:]
        if DOMAIN_LIKE_RE.match(title_clean):
            return title_clean
        # Handle titles like "Page Title - example.com" or "example.com/path"
        for token in re.split(r"[\s|·—-]+", title_clean):
            token_host = token.split("/")[0]
            if DOMAIN_LIKE_RE.match(token_host):
                return token_host
    return host


def http_post_json(
    url: str,
    headers: Dict[str, str],
    payload: Dict[str, Any],
    timeout: int = 60,
) -> Dict[str, Any]:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"HTTP {exc.code} from {url}: {detail}") from exc


def query_gemini(
    prompt: str,
    api_key: str,
    model: str = "gemini-4-hydrogen",
    api_version: str = "v1",
    timeout: int = 90,
) -> Dict[str, Any]:
    """Query Gemini Interactions API with Google Search grounding."""
    endpoint = f"https://generativelanguage.googleapis.com/{api_version}/interactions"
    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json",
        "Api-Revision": "2026-05-20",
    }
    payload = {
        "model": model,
        "input": prompt,
        "tools": [{"type": "google_search"}],
        "store": False,
    }
    resp = http_post_json(endpoint, headers=headers, payload=payload, timeout=timeout)

    text_parts: List[str] = []
    citations: List[Dict[str, str]] = []
    search_queries: List[str] = []

    for step in resp.get("steps") or []:
        step_type = step.get("type")
        if step_type == "google_search_call":
            args = step.get("arguments") or {}
            queries = args.get("queries") or []
            if isinstance(queries, list):
                search_queries.extend(str(q) for q in queries if q)
        elif step_type == "model_output":
            for block in step.get("content") or []:
                if block.get("type") != "text":
                    continue
                text = block.get("text") or ""
                if text:
                    text_parts.append(text)
                for ann in block.get("annotations") or []:
                    if ann.get("type") == "url_citation":
                        url = str(ann.get("url") or "")
                        title = str(ann.get("title") or "")
                        start = ann.get("start_index")
                        end = ann.get("end_index")
                        snippet = ""
                        if isinstance(start, int) and isinstance(end, int) and 0 <= start < end <= len(text):
                            snippet = text[start:end].strip()
                        citations.append(
                            {
                                "url": url,
                                "title": title,
                                "domain": extract_domain(url, title),
                                "cited_text": snippet[:200],
                            }
                        )

    full_text = "\n".join(text_parts).strip()
    return {
        "engine": "gemini",
        "model": model,
        "answer_text": full_text,
        "search_queries": search_queries,
        "citations": dedupe_citations(citations, full_text),
    }


def query_openai(
    prompt: str,
    api_key: str,
    model: str = "gpt-4.1-mini",
    timeout: int = 90,
) -> Dict[str, Any]:
    """Query OpenAI Responses API with built-in web search."""
    endpoint = "https://api.openai.com/v1/responses"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "input": prompt,
        "tools": [{"type": "web_search_preview"}],
    }
    resp = http_post_json(endpoint, headers=headers, payload=payload, timeout=timeout)

    text_parts: List[str] = []
    citations: List[Dict[str, str]] = []
    search_queries: List[str] = []

    for item in resp.get("output") or []:
        item_type = item.get("type")
        if item_type == "web_search_call":
            action = item.get("action") or {}
            if action.get("query"):
                search_queries.append(str(action["query"]))
        elif item_type == "message":
            for content in item.get("content") or []:
                text = content.get("text") or ""
                if text:
                    text_parts.append(text)
                for ann in content.get("annotations") or []:
                    if ann.get("type") == "url_citation":
                        url = str(ann.get("url") or "")
                        title = str(ann.get("title") or "")
                        citations.append(
                            {
                                "url": url,
                                "title": title,
                                "domain": extract_domain(url, title),
                                "cited_text": "",
                            }
                        )

    full_text = "\n".join(text_parts).strip()
    return {
        "engine": "openai",
        "model": model,
        "answer_text": full_text,
        "search_queries": search_queries,
        "citations": dedupe_citations(citations, full_text),
    }


def query_perplexity(
    prompt: str,
    api_key: str,
    model: str = "sonar",
    timeout: int = 90,
) -> Dict[str, Any]:
    """Query Perplexity Sonar API with live search citations."""
    endpoint = "https://api.perplexity.ai/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
    }
    resp = http_post_json(endpoint, headers=headers, payload=payload, timeout=timeout)

    choices = resp.get("choices") or []
    full_text = ""
    if choices:
        full_text = str((choices[0].get("message") or {}).get("content") or "").strip()

    citations: List[Dict[str, str]] = []
    for item in resp.get("search_results") or []:
        if isinstance(item, dict) and item.get("url"):
            url = str(item["url"])
            title = str(item.get("title") or "")
            citations.append(
                {
                    "url": url,
                    "title": title,
                    "domain": extract_domain(url, title),
                    "cited_text": "",
                }
            )
    for url in resp.get("citations") or []:
        if isinstance(url, str) and url:
            citations.append(
                {
                    "url": url,
                    "title": "",
                    "domain": extract_domain(url),
                    "cited_text": "",
                }
            )

    return {
        "engine": "perplexity",
        "model": model,
        "answer_text": full_text,
        "search_queries": [],
        "citations": dedupe_citations(citations, full_text),
    }


def dedupe_citations(citations: List[Dict[str, str]], answer_text: str) -> List[Dict[str, str]]:
    seen = set()
    merged: List[Dict[str, str]] = []

    for c in citations:
        url = str(c.get("url") or "").strip()
        title = str(c.get("title") or "").strip()
        domain = c.get("domain") or extract_domain(url, title)
        key = (normalize_url(url) if url else "", domain)
        if not key[0] and not key[1]:
            continue
        if key in seen:
            continue
        seen.add(key)
        merged.append(
            {
                "url": url,
                "title": title,
                "domain": domain,
                "cited_text": str(c.get("cited_text") or ""),
            }
        )

    for match in URL_RE.findall(answer_text):
        norm = normalize_url(match)
        domain = extract_domain(norm)
        key = (norm, domain)
        if key not in seen:
            seen.add(key)
            merged.append({"url": norm, "title": "", "domain": domain, "cited_text": ""})

    return merged


def classify_result(
    raw: Dict[str, Any],
    site_domain: str,
    target_page: str,
    secondary_page: str,
    brand_signals: List[str],
) -> Dict[str, Any]:
    site_domain_l = site_domain.lower()
    target_norm = normalize_url(target_page) if target_page else ""
    secondary_norm = normalize_url(secondary_page) if secondary_page else ""

    citations = raw.get("citations") or []
    answer_text = raw.get("answer_text") or ""
    answer_l = answer_text.lower()

    cited_urls = [normalize_url(c.get("url", "")) for c in citations if c.get("url")]
    cited_domains = [c.get("domain", "").lower() for c in citations if c.get("domain")]

    site_cited = (
        any(site_domain_l in u.lower() for u in cited_urls)
        or any(d == site_domain_l or d.endswith("." + site_domain_l) for d in cited_domains)
        or any(site_domain_l in (c.get("title") or "").lower() for c in citations)
    )

    target_hit = bool(target_norm and any(u == target_norm for u in cited_urls))
    secondary_hit = bool(secondary_norm and any(u == secondary_norm for u in cited_urls))

    matched_signals = [
        sig
        for sig in brand_signals
        if sig.lower() in answer_l
        or any(sig.lower() in (c.get("url") or "").lower() or sig.lower() in (c.get("title") or "").lower() for c in citations)
    ]

    if target_hit or secondary_hit:
        status = "CITED_TARGET"
    elif site_cited:
        status = "CITED_SITE"
    elif matched_signals:
        status = "MENTIONED_ENTITY"
    else:
        status = "MISS"

    third_party_domains = sorted(
        {
            d
            for d in cited_domains
            if d and d != site_domain_l and not d.endswith("." + site_domain_l) and d not in REDIRECT_HOSTS
        }
    )

    return {
        "engine": raw["engine"],
        "model": raw["model"],
        "status": status,
        "target_hit": target_hit,
        "secondary_hit": secondary_hit,
        "site_cited": site_cited,
        "matched_signals": matched_signals,
        "search_queries": raw.get("search_queries") or [],
        "citations": citations,
        "third_party_domains": third_party_domains,
        "answer_excerpt": answer_text[:400],
    }


def detect_available_engines() -> Dict[str, Optional[str]]:
    return {
        "gemini": os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"),
        "openai": os.environ.get("OPENAI_API_KEY"),
        "perplexity": os.environ.get("PERPLEXITY_API_KEY"),
    }


def verify_target_pages_in_site(suite: Dict[str, Any]) -> Tuple[int, List[str]]:
    """Verify target_page and secondary_page paths exist in built _site/ directory."""
    if not SITE_DIR.exists():
        return 0, []
    site_domain = str(suite.get("site_domain") or "jigyasa-grover.github.io").lower()
    checked = 0
    missing: List[str] = []
    for track_name, track in (suite.get("tracks") or {}).items():
        for field in ("target_page", "secondary_page"):
            url = track.get(field)
            if not url:
                continue
            parsed = urllib.parse.urlsplit(url)
            if parsed.netloc.lower() != site_domain:
                continue
            checked += 1
            rel = parsed.path.lstrip("/")
            candidate_dir = SITE_DIR / rel / "index.html"
            candidate_file = SITE_DIR / rel
            if not candidate_dir.exists() and not candidate_file.exists():
                missing.append(f"{track_name}.{field}: {url}")
    return checked, missing


def compute_summary(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    total = len(results)
    counts = collections.Counter(r["status"] for r in results)
    by_track: Dict[str, Dict[str, int]] = {}
    by_engine: Dict[str, Dict[str, int]] = {}
    earn_domains: collections.Counter[str] = collections.Counter()
    contest_pages: collections.Counter[str] = collections.Counter()

    for r in results:
        t_bucket = by_track.setdefault(r["track"], {"total": 0, "cited": 0, "mentioned": 0, "miss": 0})
        e_bucket = by_engine.setdefault(r["engine"], {"total": 0, "cited": 0, "mentioned": 0, "miss": 0})
        for bucket in (t_bucket, e_bucket):
            bucket["total"] += 1
            if r["status"] in ("CITED_TARGET", "CITED_SITE"):
                bucket["cited"] += 1
            elif r["status"] == "MENTIONED_ENTITY":
                bucket["mentioned"] += 1
            else:
                bucket["miss"] += 1

        if r["status"] not in ("CITED_TARGET", "CITED_SITE"):
            for d in r.get("third_party_domains") or []:
                earn_domains[d] += 1
            if r.get("target_page"):
                contest_pages[r["target_page"]] += 1

    cited_total = counts["CITED_TARGET"] + counts["CITED_SITE"]
    visible_total = cited_total + counts["MENTIONED_ENTITY"]
    return {
        "total_checks": total,
        "cited_target": counts["CITED_TARGET"],
        "cited_site": counts["CITED_SITE"],
        "mentioned_entity": counts["MENTIONED_ENTITY"],
        "miss": counts["MISS"],
        "errors": counts["ERROR"],
        "site_citation_rate": round(cited_total / total, 4) if total else 0.0,
        "entity_visibility_rate": round(visible_total / total, 4) if total else 0.0,
        "by_track": by_track,
        "by_engine": by_engine,
        "top_earn_domains": earn_domains.most_common(15),
        "top_contest_pages": contest_pages.most_common(10),
    }


def compute_diff(prev_report: Dict[str, Any], curr_report: Dict[str, Any]) -> Dict[str, Any]:
    rank_order = {"ERROR": -1, "MISS": 0, "MENTIONED_ENTITY": 1, "CITED_SITE": 2, "CITED_TARGET": 3}

    prev_map = {
        (r["track"], r["prompt"], r["engine"]): r["status"]
        for r in (prev_report.get("results") or [])
    }
    curr_map = {
        (r["track"], r["prompt"], r["engine"]): r["status"]
        for r in (curr_report.get("results") or [])
    }

    gained: List[Dict[str, str]] = []
    lost: List[Dict[str, str]] = []

    for key, curr_status in curr_map.items():
        if key not in prev_map:
            continue
        prev_status = prev_map[key]
        if rank_order.get(curr_status, 0) > rank_order.get(prev_status, 0):
            gained.append({"track": key[0], "prompt": key[1], "engine": key[2], "from": prev_status, "to": curr_status})
        elif rank_order.get(curr_status, 0) < rank_order.get(prev_status, 0):
            lost.append({"track": key[0], "prompt": key[1], "engine": key[2], "from": prev_status, "to": curr_status})

    prev_sum = prev_report.get("summary") or {}
    curr_sum = curr_report.get("summary") or {}
    return {
        "baseline_date": prev_report.get("run_date"),
        "current_date": curr_report.get("run_date"),
        "citation_rate_delta": round(
            float(curr_sum.get("site_citation_rate", 0.0)) - float(prev_sum.get("site_citation_rate", 0.0)),
            4,
        ),
        "visibility_rate_delta": round(
            float(curr_sum.get("entity_visibility_rate", 0.0)) - float(prev_sum.get("entity_visibility_rate", 0.0)),
            4,
        ),
        "gained": gained,
        "lost": lost,
    }


def render_markdown_report(report: Dict[str, Any]) -> str:
    s = report["summary"]
    lines: List[str] = [
        f"# Monthly AEO Citation Scorecard ({report['run_date']})",
        "",
        f"- **Suite version:** `{report['suite_version']}` (`{report['site_domain']}`)",
        f"- **Engines tested:** {', '.join(report['engines_run'])}",
        f"- **Site Citation Rate:** **{s['site_citation_rate']*100:.1f}%** ({s['cited_target']} target-page + {s['cited_site']} other-page / {s['total_checks']} checks)",
        f"- **Total Entity Visibility (Site + Mention):** **{s['entity_visibility_rate']*100:.1f}%** ({s['mentioned_entity']} third-party/entity mentions, {s['miss']} misses)",
        "",
    ]

    diff = report.get("diff")
    if diff:
        lines.extend(
            [
                f"## Month-over-Month Diff (vs. {diff['baseline_date']})",
                "",
                f"- **Site Citation Rate Delta:** `{diff['citation_rate_delta']*100:+.1f} pp`",
                f"- **Entity Visibility Delta:** `{diff['visibility_rate_delta']*100:+.1f} pp`",
                f"- **Gained:** {len(diff['gained'])} | **Lost:** {len(diff['lost'])}",
                "",
            ]
        )
        if diff["gained"]:
            lines.append("### Improved Prompts")
            for g in diff["gained"]:
                lines.append(f"- `[{g['engine']}]` `{g['from']} -> {g['to']}` ({g['track']}): {g['prompt']}")
            lines.append("")
        if diff["lost"]:
            lines.append("### Regressed Prompts (Refresh Candidates)")
            for item in diff["lost"]:
                lines.append(f"- `[{item['engine']}]` `{item['from']} -> {item['to']}` ({item['track']}): {item['prompt']}")
            lines.append("")

    lines.extend(["## By Track", "", "| Track | Checks | Site Cited | Entity Mention | Miss |", "| --- | ---: | ---: | ---: | ---: |"])
    for track_name, b in s["by_track"].items():
        lines.append(f"| `{track_name}` | {b['total']} | {b['cited']} | {b['mentioned']} | {b['miss']} |")
    lines.append("")

    if s["top_earn_domains"]:
        lines.extend(["## Top Third-Party Domains Cited on Misses (EARN Gaps)", "", "| Domain | Miss Appearances |", "| --- | ---: |"])
        for dom, cnt in s["top_earn_domains"]:
            lines.append(f"| `{dom}` | {cnt} |")
        lines.append("")

    if s["top_contest_pages"]:
        lines.extend(["## Target Pages Missing Citations (CONTEST Gaps)", "", "| Target Page | Missed Checks |", "| --- | ---: |"])
        for page, cnt in s["top_contest_pages"]:
            lines.append(f"| {page} | {cnt} |")
        lines.append("")

    lines.extend(["## Per-Prompt Results", ""])
    for r in report["results"]:
        doms = ", ".join(r.get("third_party_domains")[:5]) or "none"
        lines.append(f"- **[{r['status']}]** `{r['engine']}` (`{r['track']}`) — {r['prompt']}")
        lines.append(f"  - Target: {r['target_page']} | Top third-party domains: `{doms}`")
        if r.get("error"):
            lines.append(f"  - Error: `{r['error']}`")

    return "\n".join(lines) + "\n"


def write_manual_checklist(suite: Dict[str, Any], out_dir: Path, selected_tracks: Optional[List[str]]) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    month_slug = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m")
    out_path = out_dir / f"{month_slug}-manual-checklist.md"
    engines = suite.get("engines") or ["Gemini", "ChatGPT Search", "Perplexity", "Claude", "Google AI Mode"]

    lines: List[str] = [
        f"# Monthly Manual AEO Citation Checklist ({month_slug})",
        "",
        "Use this sheet for engines without API keys (e.g., ChatGPT web, Claude web, Google AI Mode).",
        "Score each cell as `CITED_TARGET`, `CITED_SITE`, `MENTIONED`, or `MISS` and note competing domains.",
        "",
    ]
    header = "| # | Prompt | " + " | ".join(engines) + " | Competing Domains (EARN gap) |"
    sep = "| ---: | --- | " + " | ".join("---" for _ in engines) + " | --- |"

    idx = 0
    for track_name, track in (suite.get("tracks") or {}).items():
        if selected_tracks and track_name not in selected_tracks:
            continue
        lines.append(f"## `{track_name}`")
        lines.append(f"- Target: {track.get('target_page', '')}")
        if track.get("secondary_page"):
            lines.append(f"- Secondary: {track['secondary_page']}")
        lines.append("")
        lines.append(header)
        lines.append(sep)
        for prompt in track.get("prompts") or []:
            idx += 1
            blanks = " | ".join(" " for _ in engines)
            lines.append(f"| {idx} | {prompt} | {blanks} | |")
        lines.append("")

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def find_latest_baseline(out_dir: Path, exclude_path: Optional[Path] = None) -> Optional[Path]:
    if not out_dir.exists():
        return None
    candidates = sorted(
        p for p in out_dir.glob("*-aeo-eval.json")
        if exclude_path is None or p.resolve() != exclude_path.resolve()
    )
    return candidates[-1] if candidates else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Run monthly AEO citation evaluation for jigyasa-grover.github.io.")
    parser.add_argument("--suite", type=Path, default=DEFAULT_SUITE, help="Path to aeo_prompts.yml")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Directory for gitignored reports")
    parser.add_argument("--engines", default="auto", help="Comma-separated: auto, gemini, openai, perplexity")
    parser.add_argument("--track", action="append", help="Filter to specific track(s); repeatable")
    parser.add_argument("--limit", type=int, default=0, help="Optional max prompts to run (0 = all)")
    parser.add_argument("--delay", type=float, default=0.5, help="Delay seconds between API calls")
    parser.add_argument("--gemini-model", default="gemini-4-hydrogen", help="Gemini model ID (Interactions API)")
    parser.add_argument("--gemini-api-version", default="v1", help="Gemini Interactions API version (v1 or v1beta)")
    parser.add_argument("--openai-model", default="gpt-4.1-mini", help="OpenAI Responses model ID")
    parser.add_argument("--perplexity-model", default="sonar", help="Perplexity model ID")
    parser.add_argument("--baseline", type=Path, default=None, help="Prior JSON report for month-over-month diff")
    parser.add_argument("--dry-run", action="store_true", help="Validate suite, target pages, and API env vars without calling APIs")
    parser.add_argument("--manual-checklist", action="store_true", help="Generate a monthly manual checklist Markdown sheet")
    parser.add_argument("--diff", nargs=2, metavar=("PREV_JSON", "CURR_JSON"), help="Diff two saved JSON reports and exit")
    args = parser.parse_args()

    if args.diff:
        prev = json.loads(Path(args.diff[0]).read_text(encoding="utf-8"))
        curr = json.loads(Path(args.diff[1]).read_text(encoding="utf-8"))
        diff = compute_diff(prev, curr)
        print(json.dumps(diff, indent=2))
        return 0

    suite = load_prompt_suite(args.suite)
    tracks = suite.get("tracks") or {}
    if not tracks:
        print(f"ERROR: No tracks found in {args.suite}", file=sys.stderr)
        return 1

    if args.track:
        unknown = [t for t in args.track if t not in tracks]
        if unknown:
            print(f"ERROR: Unknown track(s): {', '.join(unknown)}. Valid: {', '.join(tracks)}", file=sys.stderr)
            return 1

    if args.manual_checklist:
        out_path = write_manual_checklist(suite, args.out_dir, args.track)
        print(f"Wrote manual checklist: {out_path}")
        return 0

    keys = detect_available_engines()
    if args.engines == "auto":
        selected_engines = [name for name, val in keys.items() if val]
    else:
        selected_engines = [e.strip().lower() for e in args.engines.split(",") if e.strip()]

    prompt_items: List[Dict[str, str]] = []
    for track_name, track in tracks.items():
        if args.track and track_name not in args.track:
            continue
        for prompt in track.get("prompts") or []:
            prompt_items.append(
                {
                    "track": track_name,
                    "target_page": str(track.get("target_page") or ""),
                    "secondary_page": str(track.get("secondary_page") or ""),
                    "prompt": str(prompt),
                }
            )
    if args.limit > 0:
        prompt_items = prompt_items[: args.limit]

    checked_pages, missing_pages = verify_target_pages_in_site(suite)

    if args.dry_run:
        print(f"AEO Prompt Suite: {args.suite} (v{suite.get('version', '?')})")
        print(f"Site domain:      {suite.get('site_domain', 'jigyasa-grover.github.io')}")
        print(f"Tracks:           {len(tracks)} | Prompts selected: {len(prompt_items)}")
        for t_name, t_val in tracks.items():
            marker = "*" if (not args.track or t_name in args.track) else " "
            print(f"  {marker} {t_name}: {len(t_val.get('prompts') or [])} prompts -> {t_val.get('target_page', '')}")
        if SITE_DIR.exists():
            print(f"_site/ route check: {checked_pages} target/secondary URLs checked, {len(missing_pages)} missing")
            for m in missing_pages:
                print(f"  MISSING: {m}", file=sys.stderr)
        else:
            print("_site/ not built yet (run `make build` to verify target URLs).")
        print("Configured API keys:")
        for eng in ("gemini", "openai", "perplexity"):
            state = "SET" if keys[eng] else "not set"
            print(f"  - {eng:10s}: {state}")
        return 1 if missing_pages else 0

    if not selected_engines:
        print(
            "No search API keys found in environment (GEMINI_API_KEY, OPENAI_API_KEY, or PERPLEXITY_API_KEY).\n"
            "Set at least one key to run automated checks, e.g.:\n"
            "  GEMINI_API_KEY=... python3 scripts/run_aeo_eval.py --engines gemini\n"
            "Or generate a manual scorecard with:\n"
            "  python3 scripts/run_aeo_eval.py --manual-checklist",
            file=sys.stderr,
        )
        return 2

    missing_keys = [e for e in selected_engines if not keys.get(e)]
    if missing_keys:
        print(f"ERROR: Missing API key(s) for requested engine(s): {', '.join(missing_keys)}", file=sys.stderr)
        return 2

    site_domain = str(suite.get("site_domain") or "jigyasa-grover.github.io")
    brand_signals = list(suite.get("brand_signals") or [site_domain, "jigyasa grover"])

    results: List[Dict[str, Any]] = []
    total_calls = len(prompt_items) * len(selected_engines)
    call_idx = 0

    for item in prompt_items:
        for eng in selected_engines:
            call_idx += 1
            print(f"[{call_idx}/{total_calls}] {eng:10s} | {item['track']} | {item['prompt'][:72]}")
            try:
                if eng == "gemini":
                    raw = query_gemini(
                        item["prompt"],
                        api_key=str(keys["gemini"]),
                        model=args.gemini_model,
                        api_version=args.gemini_api_version,
                    )
                elif eng == "openai":
                    raw = query_openai(
                        item["prompt"],
                        api_key=str(keys["openai"]),
                        model=args.openai_model,
                    )
                elif eng == "perplexity":
                    raw = query_perplexity(
                        item["prompt"],
                        api_key=str(keys["perplexity"]),
                        model=args.perplexity_model,
                    )
                else:
                    raise ValueError(f"Unsupported engine: {eng}")

                classified = classify_result(
                    raw,
                    site_domain=site_domain,
                    target_page=item["target_page"],
                    secondary_page=item["secondary_page"],
                    brand_signals=brand_signals,
                )
                results.append({**item, **classified})
                print(f"    -> {classified['status']} (citations: {len(classified['citations'])})")
            except Exception as exc:
                results.append(
                    {
                        **item,
                        "engine": eng,
                        "model": "",
                        "status": "ERROR",
                        "target_hit": False,
                        "secondary_hit": False,
                        "site_cited": False,
                        "matched_signals": [],
                        "search_queries": [],
                        "citations": [],
                        "third_party_domains": [],
                        "answer_excerpt": "",
                        "error": str(exc),
                    }
                )
                print(f"    -> ERROR: {exc}", file=sys.stderr)
            if args.delay > 0 and call_idx < total_calls:
                time.sleep(args.delay)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    run_date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    json_path = args.out_dir / f"{run_date}-aeo-eval.json"
    md_path = args.out_dir / f"{run_date}-aeo-eval.md"

    report: Dict[str, Any] = {
        "run_date": run_date,
        "suite_version": str(suite.get("version") or "1.1"),
        "site_domain": site_domain,
        "engines_run": selected_engines,
        "summary": compute_summary(results),
        "results": results,
    }

    baseline_path = args.baseline or find_latest_baseline(args.out_dir, exclude_path=json_path)
    if baseline_path and baseline_path.exists():
        prev_report = json.loads(baseline_path.read_text(encoding="utf-8"))
        report["diff"] = compute_diff(prev_report, report)

    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown_report(report), encoding="utf-8")

    s = report["summary"]
    print("")
    print(f"Saved JSON report:     {json_path}")
    print(f"Saved Markdown report: {md_path}")
    print(
        f"Summary: Site cited {s['cited_target'] + s['cited_site']}/{s['total_checks']} "
        f"({s['site_citation_rate']*100:.1f}%) | "
        f"Entity visibility {s['entity_visibility_rate']*100:.1f}% | "
        f"Misses {s['miss']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
