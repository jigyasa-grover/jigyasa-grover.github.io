#!/usr/bin/env python3
"""Sync jigyasa-grover.github.io posts to jigyasagrover.wordpress.com via WordPress.com REST API v2.

Designed to run both locally and from .github/workflows/sync-wordpress.yml:
- Pure Python 3 stdlib (zero pip dependencies).
- Detects changed/new non-archival posts automatically on push (`--changed-since HEAD~1`).
- Reuses scripts/build_wp_payloads.py so WordPress receives identical, validated Gutenberg
  blocks (striped auto-width tables, uncropped core/gallery grids, 2x Retina PNG figures,
  native figcaptions, and 100% canonical https://jigyasa-grover.github.io/... links).
- Prevents duplicates on brand-new posts by querying existing WordPress posts before creating.
- Fails gracefully into dry-run mode (with setup instructions) if WPCOM_ACCESS_TOKEN is unset.
"""

from __future__ import annotations

import argparse
import email.utils
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import build_wp_payloads as bwp  # noqa: E402

POSTS_DIR = REPO_ROOT / "_posts"
WP_PNG_DIR = REPO_ROOT / "assets" / "images" / "opt" / "wp-png"
API_BASE = "https://public-api.wordpress.com/wp/v2/sites"


def is_indexed_post(post_path: Path) -> bool:
    if not post_path.exists() or post_path.suffix != ".md":
        return False
    txt = post_path.read_text(encoding="utf-8", errors="replace")
    fm = txt.split("---", 2)[1] if txt.startswith("---") else ""
    if "archival: true" in fm or "noindex: true" in fm or "permalink: /archive/" in fm:
        return False
    return True


def slug_from_post_path(post_path: Path) -> str:
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", post_path.stem)


def discover_changed_slugs(base_ref: str) -> list[str]:
    """Return sorted indexed post slugs changed since `base_ref` (including SVG plate changes)."""
    try:
        out = subprocess.check_output(
            ["git", "diff", "--name-only", "--diff-filter=ACMR", base_ref, "HEAD"],
            cwd=REPO_ROOT,
            text=True,
        )
    except subprocess.CalledProcessError as exc:
        print(f"Warning: git diff against {base_ref} failed ({exc}); skipping diff detection.")
        return []

    changed_files = [ln.strip() for ln in out.splitlines() if ln.strip()]
    slugs: set[str] = set()
    changed_svgs: set[str] = set()

    for rel in changed_files:
        p = REPO_ROOT / rel
        if rel.startswith("_posts/") and rel.endswith(".md") and is_indexed_post(p):
            slugs.add(slug_from_post_path(p))
        elif rel.startswith("assets/images/opt/") and rel.endswith(".svg"):
            changed_svgs.add(Path(rel).name)
        elif rel.startswith("assets/images/opt/wp-png/") and rel.endswith(".png"):
            changed_svgs.add(Path(rel).stem + ".svg")
            if Path(rel).stem.startswith("oss-ed-"):
                slugs.add("OpenSourceInTheEraOfAI")

    if changed_svgs:
        for post_path in sorted(POSTS_DIR.glob("*.md")):
            if not is_indexed_post(post_path):
                continue
            txt = post_path.read_text(encoding="utf-8", errors="replace")
            if any(svg in txt for svg in changed_svgs):
                slugs.add(slug_from_post_path(post_path))

    return sorted(slugs)


def wait_for_github_pages_deploy(max_wait_s: int = 180) -> bool:
    """Wait until GitHub Pages serves this commit so newly pushed PNGs/images resolve HTTP 200."""
    try:
        commit_ts = int(
            subprocess.check_output(
                ["git", "show", "-s", "--format=%ct", "HEAD"], cwd=REPO_ROOT, text=True
            ).strip()
        )
    except Exception:
        return False

    probe_url = f"{bwp.SITE_URL}/sitemap.xml"
    deadline = time.time() + max_wait_s
    while time.time() < deadline:
        try:
            req = urllib.request.Request(probe_url, method="HEAD")
            with urllib.request.urlopen(req, timeout=10) as resp:
                lm = resp.headers.get("Last-Modified")
                if resp.status == 200 and lm:
                    live_ts = int(email.utils.parsedate_to_datetime(lm).timestamp())
                    if live_ts >= commit_ts:
                        print(f"GitHub Pages deploy verified live (Last-Modified: {lm}).")
                        return True
        except Exception:
            pass
        time.sleep(10)
    print(f"Warning: GitHub Pages did not surpass commit timestamp within {max_wait_s}s; proceeding.")
    return False


def wp_api_request(
    site_id: str,
    endpoint: str,
    token: str,
    method: str = "GET",
    payload: dict[str, Any] | None = None,
) -> dict[str, Any] | list[Any]:
    url = f"{API_BASE}/{site_id}/{endpoint.lstrip('/')}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "User-Agent": "jigyasa-grover-wp-sync/1.0",
    }
    if data is not None:
        headers["Content-Type"] = "application/json; charset=utf-8"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")[:800]
        raise RuntimeError(f"WordPress API {method} {url} -> HTTP {exc.code}: {err_body}") from exc


def find_existing_wp_post_id(
    site_id: str, token: str, slug: str, title: str, canonical_url: str
) -> int | None:
    """Search WordPress.com before creating a post to prevent accidental duplicates."""
    clean_query = re.sub(r"[^\w\s-]", " ", title).strip()[:80]
    params = urllib.parse.urlencode(
        {"search": clean_query, "per_page": 10, "status": "publish,draft,pending,future"}
    )
    try:
        results = wp_api_request(site_id, f"posts?{params}", token, method="GET")
    except Exception as exc:
        print(f"Warning: duplicate lookup for {slug} failed ({exc}); skipping lookup.")
        return None
    if not isinstance(results, list):
        return None

    norm_slug = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")
    norm_title = re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()

    for item in results:
        if not isinstance(item, dict):
            continue
        rendered_content = (
            item.get("content", {}).get("rendered", "")
            if isinstance(item.get("content"), dict)
            else str(item.get("content", ""))
        )
        if canonical_url in rendered_content:
            return int(item["id"])
        item_slug = str(item.get("slug", "")).lower()
        if item_slug == norm_slug:
            return int(item["id"])
        item_title = (
            item.get("title", {}).get("rendered", "")
            if isinstance(item.get("title"), dict)
            else str(item.get("title", ""))
        )
        if re.sub(r"[^a-z0-9]+", " ", item_title.lower()).strip() == norm_title:
            return int(item["id"])
    return None


def write_step_summary(lines: list[str]) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync Jekyll posts to WordPress.com via REST API v2.")
    parser.add_argument("--changed-since", help="Git ref (e.g. HEAD~1) to auto-detect changed posts.")
    parser.add_argument("--slug", action="append", default=[], help="Specific post slug(s) to sync.")
    parser.add_argument("--all", action="store_true", help="Sync all mapped posts in _data/wp_sync_map.yml.")
    parser.add_argument("--dry-run", action="store_true", help="Validate & print actions without writing.")
    parser.add_argument(
        "--wait-for-deploy",
        action="store_true",
        help="Wait for GitHub Pages to publish HEAD before syncing to WordPress.",
    )
    parser.add_argument(
        "--new-post-status",
        choices=("publish", "draft"),
        default="publish",
        help="Status for brand-new posts created on WordPress (default: publish).",
    )
    parser.add_argument(
        "--email-subscribers",
        action="store_true",
        help="Allow Jetpack to email WordPress subscribers on brand-new posts (default: off).",
    )
    parser.add_argument(
        "--mode",
        choices=("full", "summary"),
        default="full",
        help="Sync mode: 'full' (complete Gutenberg article, default) or 'summary' (opt-in executive brief).",
    )
    args = parser.parse_args()

    cfg = bwp.load_wp_sync_config()
    site_id = str(cfg.get("site_id", "85353613"))
    site_url = str(cfg.get("site_url", "https://jigyasagrover.wordpress.com")).rstrip("/")
    by_slug = {entry["slug"]: entry for entry in cfg["posts"]}

    target_slugs: list[str] = []
    if args.slug:
        target_slugs = [s.strip() for s in args.slug if s.strip()]
    elif args.all:
        target_slugs = [entry["slug"] for entry in cfg["posts"]]
    elif args.changed_since:
        target_slugs = discover_changed_slugs(args.changed_since)
    else:
        parser.error("Provide one of --changed-since, --slug, or --all.")

    if not target_slugs:
        print("No indexed blog posts changed — nothing to sync to WordPress.")
        write_step_summary(["### WordPress Sync", "No indexed blog posts changed in this push."])
        return

    # Build and validate every target payload BEFORE touching the network
    payloads: list[dict[str, Any]] = []
    for slug in target_slugs:
        entry = by_slug.get(slug, {"slug": slug, "wp_id": None})
        payload = bwp.build_payload_for_slug(
            slug,
            wp_id=entry.get("wp_id"),
            date_override=entry.get("date"),
            has_deck=bool(entry.get("has_deck")),
            mode=args.mode,
        )
        payloads.append(payload)

    token = os.environ.get("WPCOM_ACCESS_TOKEN", "").strip()
    effective_dry_run = args.dry_run or not token

    if not token and not args.dry_run:
        msg = (
            "WPCOM_ACCESS_TOKEN secret is not configured yet — running in validation/dry-run mode.\n"
            "Add WPCOM_ACCESS_TOKEN in GitHub Settings -> Secrets and variables -> Actions to enable live sync."
        )
        print(msg)
        summary = [
            "### WordPress Sync (Dry-Run — `WPCOM_ACCESS_TOKEN` not set)",
            "",
            "All changed posts passed Gutenberg block & canonical-link validation:",
            "",
            "| Action | Slug | WP Post ID | Chars | Images | Galleries | Tables |",
            "| --- | --- | --- | ---: | ---: | ---: | ---: |",
        ]
        for p in payloads:
            act = "UPDATE" if p["wp_id"] else f"CREATE ({args.new_post_status})"
            pid = f"#{p['wp_id']}" if p["wp_id"] else "auto"
            summary.append(
                f"| {act} | `{p['slug']}` | {pid} | {p['chars']} | {p['img_count']} | {p['gallery_count']} | {p['table_count']} |"
            )
        summary.extend(
            [
                "",
                "> To enable automatic live sync, add your WordPress.com OAuth2 Bearer token as repository secret `WPCOM_ACCESS_TOKEN`.",
            ]
        )
        write_step_summary(summary)
        return

    if args.wait_for_deploy and not effective_dry_run:
        wait_for_github_pages_deploy()

    summary_rows = [
        f"### WordPress Sync ({'Dry-Run' if effective_dry_run else 'Live'}) — `{site_url}`",
        "",
        "| Action | Slug | WP ID | Status | Links |",
        "| --- | --- | --- | --- | --- |",
    ]

    for p in payloads:
        slug = p["slug"]
        wp_id = p["wp_id"]

        if effective_dry_run:
            action = f"DRY-RUN UPDATE #{wp_id}" if wp_id else f"DRY-RUN CREATE ({args.new_post_status})"
            print(
                f"  {action:24} | {slug:44} | {p['chars']:6d} ch | "
                f"{p['img_count']:2d} img | {p['gallery_count']} gal | {p['table_count']:2d} tbl"
            )
            summary_rows.append(f"| {action} | `{slug}` | {wp_id or 'auto'} | dry-run | `{p['canonical_url']}` |")
            continue

        if wp_id is None:
            wp_id = find_existing_wp_post_id(site_id, token, slug, p["title"], p["canonical_url"])

        if wp_id is not None:
            body: dict[str, Any] = {
                "title": p["title"],
                "content": p["content"],
            }
            if p.get("date_override"):
                body["date"] = p["date_override"]
            resp = wp_api_request(site_id, f"posts/{wp_id}", token, method="POST", payload=body)
            action_label = "UPDATED"
        else:
            body = {
                "title": p["title"],
                "content": p["content"],
                "status": args.new_post_status,
                "meta": {
                    "_jetpack_dont_email_post_to_subs": not args.email_subscribers,
                },
            }
            if p.get("date"):
                body["date"] = p["date"]
            resp = wp_api_request(site_id, "posts", token, method="POST", payload=body)
            wp_id = int(resp["id"])
            action_label = "CREATED"
            print(f"  Tip: record `slug: {slug}` -> `wp_id: {wp_id}` in _data/wp_sync_map.yml")

        status = resp.get("status", "unknown")
        link = resp.get("link", f"{site_url}/?p={wp_id}")
        edit_link = f"{site_url}/wp-admin/post.php?post={wp_id}&action=edit"
        warnings = resp.get("_content_warnings") or []
        warn_note = f" (warnings: {warnings})" if warnings else ""
        print(f"  {action_label:8} #{wp_id:<5} | {slug} -> {status} | {link}{warn_note}")
        summary_rows.append(
            f"| {action_label} | `{slug}` | `#{wp_id}` | `{status}` | [View]({link}) · [Edit]({edit_link}) |"
        )

    write_step_summary(summary_rows)


if __name__ == "__main__":
    main()
