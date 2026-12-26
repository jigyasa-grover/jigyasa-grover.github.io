#!/usr/bin/env python3
"""
Zero-dependency Tiered Internal Link Graph, Semantic Clustering & PageRank Auditor.

Crawls the built Jekyll `_site/sitemap.xml` and extracts contextual `<main>` links
(excluding global header/footer boilerplate), computes TF-IDF bigram semantic cosine
similarity across all indexed pages, runs power-iteration Internal PageRank, flags
Tier 1 downward leaks (Tier 1 -> Tier 3), and surfaces missing Tier 3 -> Tier 2
upward linking opportunities.

Usage:
    python3 scripts/audit_internal_links.py
    python3 scripts/audit_internal_links.py --json
"""
import argparse
import collections
import html as html_lib
import json
import math
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_DIR = os.path.join(ROOT, "_site")
BASE_URL = "https://jigyasa-grover.github.io"

# Canonical Tier Architecture (Tier 1 Money Pages, Tier 2 Pillars & Hubs, Tier 3 Supporting)
TIER_1_MONEY = {
    "/advisory/",
    "/partnerships/",
    "/speaking/",
    "/teaching/",
    "/work-with-me/",
}
TIER_2_PILLARS = {
    "/DifferentialPrivacy/",
    "/ProofOfWork/",
    "/OpenSourceInTheEraOfAI/",
    "/TorchTPUDoctor/",
    "/PrivacyPreservingML1/",
    "/Data-Cascades/",
    "/TechnicalAdvisoryBoardsDevToolsGTM/",
}
TIER_2_HUBS = {
    "/",
    "/about",
    "/experience/",
    "/projects/",
    "/publications/",
    "/press/",
    "/highlights/",
    "/media-kit/",
    "/pricing/",
    "/blog/",
}

MAIN_RE = re.compile(r"<main\b[^>]*>(.*?)</main>", re.I | re.S)
ANCHOR_RE = re.compile(r'<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', re.I | re.S)
TAG_RE = re.compile(r"<[^>]+>")
NOISE_RE = re.compile(r"<(script|style|svg|pre|code)\b[^>]*>.*?</\1>", re.I | re.S)

STOPWORDS = set(
    "the and for that with this from are was were have has had not but you your they "
    "their our can will all one more when how what why who into about over than also "
    "such each use using used been being make made just very only most some other "
    "through between while where after before under above within without per via its "
    "them these those there here out off up down then now new work time way first two "
    "three".split()
)


def get_tier(path: str) -> int:
    if path in TIER_1_MONEY:
        return 1
    if path in TIER_2_PILLARS or path in TIER_2_HUBS:
        return 2
    return 3


def path_to_file(path: str):
    rel = path.lstrip("/")
    for cand in (
        os.path.join(SITE_DIR, rel, "index.html"),
        os.path.join(SITE_DIR, rel + ".html"),
        os.path.join(SITE_DIR, rel),
    ):
        if os.path.isfile(cand):
            return cand
    return None


def tokenize(text: str):
    toks = [t for t in re.findall(r"[a-z][a-z0-9_+-]{2,}", text.lower()) if t not in STOPWORDS]
    bigrams = [f"{toks[i]}_{toks[i + 1]}" for i in range(len(toks) - 1)]
    return toks + bigrams


def compute_pagerank(adj: dict, damping: float = 0.85, iters: int = 50) -> dict:
    n = len(adj)
    if n == 0:
        return {}
    pr = {p: 1.0 / n for p in adj}
    for _ in range(iters):
        nxt = {p: (1.0 - damping) / n for p in adj}
        dangling = sum(pr[p] for p, outs in adj.items() if not outs)
        for p in adj:
            nxt[p] += damping * dangling / n
        for src, outs in adj.items():
            if outs:
                share = damping * pr[src] / len(outs)
                for tgt in outs:
                    nxt[tgt] += share
        pr = nxt
    return pr


def crawl_and_analyze() -> dict:
    sitemap_path = os.path.join(SITE_DIR, "sitemap.xml")
    if not os.path.isfile(sitemap_path):
        raise FileNotFoundError(f"Missing {sitemap_path}; run `bundle exec jekyll build` first.")

    tree = ET.parse(sitemap_path)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    canonical_paths = set()
    for el in tree.findall(".//sm:loc", ns):
        if not el.text:
            continue
        p = el.text.strip().replace(BASE_URL, "") or "/"
        if p != "/" and not p.endswith("/") and os.path.isfile(os.path.join(SITE_DIR, p.lstrip("/"), "index.html")):
            p += "/"
        canonical_paths.add(p)

    def normalize(href: str):
        h = href.strip()
        if h.startswith(BASE_URL):
            h = h[len(BASE_URL):]
        if not h.startswith("/"):
            return None
        h = h.split("?")[0].split("#")[0] or "/"
        for cand in (h, h + "/", h.rstrip("/") or "/"):
            if cand in canonical_paths:
                return cand
        return None

    pages = {}
    for p in sorted(canonical_paths):
        fp = path_to_file(p)
        if not fp:
            continue
        raw = open(fp, encoding="utf-8", errors="ignore").read()
        m = MAIN_RE.search(raw)
        body = m.group(1) if m else raw
        outs = set()
        for href, _ in ANCHOR_RE.findall(body):
            tgt = normalize(href)
            if tgt and tgt != p:
                outs.add(tgt)
        clean = re.sub(r"\s+", " ", html_lib.unescape(TAG_RE.sub(" ", NOISE_RE.sub(" ", body)))).strip()
        pages[p] = {"tier": get_tier(p), "outs": sorted(outs), "text": clean}

    adj = {p: [t for t in info["outs"] if t in pages] for p, info in pages.items()}
    in_map = {p: [] for p in pages}
    for src, outs in adj.items():
        for tgt in outs:
            in_map[tgt].append(src)

    pr = compute_pagerank(adj)

    # TF-IDF cosine vectors for semantic upward link discovery
    docs = {p: collections.Counter(tokenize(info["text"])) for p, info in pages.items()}
    df = collections.Counter()
    for c in docs.values():
        for term in c:
            df[term] += 1
    n = len(pages)
    vecs = {}
    for p, c in docs.items():
        v = {
            t: (1.0 + math.log(cnt)) * math.log((n + 1) / (df[t] + 1))
            for t, cnt in c.items()
            if 2 <= df[t] <= n * 0.7
        }
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        vecs[p] = {t: x / norm for t, x in v.items()}

    def cosine(a: str, b: str) -> float:
        va, vb = vecs[a], vecs[b]
        if len(va) > len(vb):
            va, vb = vb, va
        return sum(val * vb.get(k, 0.0) for k, val in va.items())

    t1_report = []
    for p in sorted(TIER_1_MONEY, key=lambda x: -pr.get(x, 0)):
        if p not in pages:
            continue
        down_t3 = [t for t in adj[p] if get_tier(t) == 3]
        t1_report.append({
            "page": p,
            "in_links": len(in_map[p]),
            "out_links": len(adj[p]),
            "pagerank_pct": round(pr[p] * 100, 2),
            "downward_t3_leaks": down_t3,
        })

    t2_report = []
    for p in sorted(TIER_2_PILLARS, key=lambda x: -pr.get(x, 0)):
        if p not in pages:
            continue
        t2_report.append({
            "page": p,
            "in_links": len(in_map[p]),
            "out_links": len(adj[p]),
            "pagerank_pct": round(pr[p] * 100, 2),
            "links_to_t1": [t for t in adj[p] if t in TIER_1_MONEY],
        })

    t3_gaps = []
    for p in sorted(pages):
        if get_tier(p) != 3:
            continue
        out_t2 = [t for t in adj[p] if t in TIER_2_PILLARS]
        missing = sorted(
            [(round(cosine(p, t2), 3), t2) for t2 in TIER_2_PILLARS if t2 in pages and t2 not in adj[p]],
            reverse=True,
        )
        strong_missing = [(s, t) for s, t in missing[:2] if s >= 0.12]
        if not out_t2 or strong_missing:
            t3_gaps.append({
                "page": p,
                "in_links": len(in_map[p]),
                "out_t2_pillars": out_t2,
                "suggested_upward_t2": strong_missing,
            })

    return {
        "indexed_pages_crawled": len(pages),
        "tier1_money_pages": t1_report,
        "tier2_flagship_pillars": t2_report,
        "tier3_upward_opportunities": t3_gaps,
    }


def main():
    parser = argparse.ArgumentParser(description="Audit tiered internal link architecture & PageRank.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = parser.parse_args()

    report = crawl_and_analyze()
    if args.json:
        print(json.dumps(report, indent=2))
        return

    print(f"Crawled {report['indexed_pages_crawled']} indexed sitemap pages (contextual <main> links)\n")
    print("TIER 1 — MONEY PAGES")
    for r in report["tier1_money_pages"]:
        leaks = ", ".join(r["downward_t3_leaks"]) or "none"
        print(f"  {r['page']:20s} | PR={r['pagerank_pct']:5.2f}% | in={r['in_links']:2d} | out={r['out_links']:2d} | T3 leaks: {leaks}")

    print("\nTIER 2 — FLAGSHIP PILLAR ESSAYS")
    for r in report["tier2_flagship_pillars"]:
        t1s = ", ".join(r["links_to_t1"])
        print(f"  {r['page']:40s} | PR={r['pagerank_pct']:5.2f}% | in={r['in_links']:2d} | out={r['out_links']:2d} | -> T1: [{t1s}]")

    print(f"\nTIER 3 — REMAINING UPWARD SEMANTIC OPPORTUNITIES ({len(report['tier3_upward_opportunities'])} pages)")
    for r in report["tier3_upward_opportunities"][:15]:
        sug = ", ".join(f"{t} ({s:.2f})" for s, t in r["suggested_upward_t2"]) or "-"
        print(f"  {r['page']:56s} | in={r['in_links']:2d} | outT2={len(r['out_t2_pillars'])} | sug=[{sug}]")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
